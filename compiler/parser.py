from typing import List, Optional
from compiler.lexer import Token, CompilerError


class Parser:
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
        self.errors: List[CompilerError] = []

    def current(self) -> Token:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else self.tokens[-1]

    def match(self, tok_type: str, value: Optional[str] = None) -> Optional[Token]:
        tok = self.current()
        if tok.type == tok_type and (value is None or tok.value == value):
            self.pos += 1
            return tok
        return None

    def expect(self, tok_type: str, value: Optional[str] = None, context: str = "") -> Optional[Token]:
        tok = self.match(tok_type, value)
        if tok:
            return tok
        expected = value if value else tok_type
        msg = f"Lazam '{expected}' walakin lqina '{self.current().value}'"
        if context:
            msg += f" f {context}"
        self.errors.append(CompilerError("Syntax", msg, self.current().line, self.current().col))
        return None

    def synchronize(self):
        while self.current().type != "EOF":
            if self.current().type == "SEP" and self.current().value in (";", "}"):
                if self.current().value == ";":
                    self.pos += 1
                return
            if self.current().type == "KEYWORD" and self.current().value in ("ahjez", "ida", "madam", "ekteb", "a9ra"):
                return
            self.pos += 1

    def parse(self):
        stmts = []
        while self.current().type != "EOF":
            start_pos = self.pos
            stmt = self.statement()
            if stmt is not None:
                stmts.append(stmt)
            else:
                self.synchronize()
            # Recovery must always advance, otherwise malformed input such as
            # a stray closing brace can keep the parser in an infinite loop.
            if self.pos == start_pos and self.current().type != "EOF":
                self.pos += 1
        return {"kind": "Program", "body": stmts}, self.errors

    def statement(self):
        tok = self.current()
        if tok.type == "KEYWORD":
            if tok.value == "ahjez":
                return self.var_decl()
            if tok.value == "ida":
                return self.if_stmt()
            if tok.value == "madam":
                return self.while_stmt()
            if tok.value == "ekteb":
                return self.print_stmt()
            if tok.value == "a9ra":
                return self.read_stmt()
        if tok.type == "SEP" and tok.value == "{":
            return self.block()
        if tok.type == "IDENT":
            return self.assign_stmt()

        self.errors.append(
            CompilerError("Syntax", f"Token machi f blasto: '{tok.value}'", tok.line, tok.col)
        )
        return None

    def var_decl(self):
        kw = self.expect("KEYWORD", "ahjez")
        ident = self.expect("IDENT", context="declaration ta3 variable")
        self.expect("SEP", ":", context="declaration ta3 variable")
        type_tok = self.expect("KEYWORD", context="declaration ta3 variable")
        var_type = type_tok.value if type_tok and type_tok.value in ("rqm", "fasila", "mantiq", "klma") else None
        if type_tok and not var_type:
            self.errors.append(
                CompilerError("Syntax", f"Type ghalat '{type_tok.value}'", type_tok.line, type_tok.col)
            )

        init_expr = None
        if self.match("OP", "="):
            init_expr = self.expression()

        self.expect("SEP", ";", context="declaration ta3 variable")
        return {
            "kind": "VarDecl",
            "name": ident.value if ident else "<error>",
            "var_type": var_type,
            "init": init_expr,
            "line": kw.line if kw else self.current().line,
            "col": kw.col if kw else self.current().col,
        }

    def assign_stmt(self):
        ident = self.expect("IDENT", context="affectation")
        self.expect("OP", "=", context="affectation")
        expr = self.expression()
        self.expect("SEP", ";", context="affectation")
        return {
            "kind": "AssignStmt",
            "name": ident.value if ident else "<error>",
            "value": expr,
            "line": ident.line if ident else self.current().line,
            "col": ident.col if ident else self.current().col,
        }

    def if_stmt(self):
        kw = self.expect("KEYWORD", "ida")
        self.expect("SEP", "(", context="chart ida")
        cond = self.expression()
        self.expect("SEP", ")", context="chart ida")
        then_block = self.block()
        else_block = None
        if self.match("KEYWORD", "wala"):
            else_block = self.block()
        return {
            "kind": "IfStmt",
            "cond": cond,
            "then": then_block,
            "else": else_block,
            "line": kw.line if kw else self.current().line,
            "col": kw.col if kw else self.current().col,
        }

    def while_stmt(self):
        kw = self.expect("KEYWORD", "madam")
        self.expect("SEP", "(", context="boucle madam")
        cond = self.expression()
        self.expect("SEP", ")", context="boucle madam")
        body = self.block()
        return {
            "kind": "WhileStmt",
            "cond": cond,
            "body": body,
            "line": kw.line if kw else self.current().line,
            "col": kw.col if kw else self.current().col,
        }

    def print_stmt(self):
        kw = self.expect("KEYWORD", "ekteb")
        self.expect("SEP", "(", context="ekteb")
        expr = self.expression()
        self.expect("SEP", ")", context="ekteb")
        self.expect("SEP", ";", context="ekteb")
        return {"kind": "PrintStmt", "expr": expr, "line": kw.line, "col": kw.col}

    def read_stmt(self):
        kw = self.expect("KEYWORD", "a9ra")
        self.expect("SEP", "(", context="a9ra")
        ident = self.expect("IDENT", context="a9ra")
        self.expect("SEP", ")", context="a9ra")
        self.expect("SEP", ";", context="a9ra")
        return {
            "kind": "ReadStmt",
            "name": ident.value if ident else "<error>",
            "line": kw.line,
            "col": kw.col,
        }

    def block(self):
        open_tok = self.expect("SEP", "{", context="bloc")
        stmts = []
        while self.current().type != "EOF" and not (self.current().type == "SEP" and self.current().value == "}"):
            start_pos = self.pos
            stmt = self.statement()
            if stmt is not None:
                stmts.append(stmt)
            else:
                self.synchronize()
            if self.pos == start_pos and self.current().type != "EOF":
                self.pos += 1
        self.expect("SEP", "}", context="bloc")
        return {
            "kind": "Block",
            "body": stmts,
            "line": open_tok.line if open_tok else 1,
            "col": open_tok.col if open_tok else 1,
        }

    def expression(self):
        return self.comparison()

    def comparison(self):
        node = self.term()
        while self.current().type == "OP" and self.current().value in ("==", "!=", "<", "<=", ">", ">="):
            op = self.current()
            self.pos += 1
            right = self.term()
            node = {"kind": "BinaryOp", "op": op.value, "left": node, "right": right, "line": op.line, "col": op.col}
        return node

    def term(self):
        node = self.factor()
        while self.current().type == "OP" and self.current().value in ("+", "-"):
            op = self.current()
            self.pos += 1
            right = self.factor()
            node = {"kind": "BinaryOp", "op": op.value, "left": node, "right": right, "line": op.line, "col": op.col}
        return node

    def factor(self):
        node = self.unary()
        while self.current().type == "OP" and self.current().value in ("*", "/"):
            op = self.current()
            self.pos += 1
            right = self.unary()
            node = {"kind": "BinaryOp", "op": op.value, "left": node, "right": right, "line": op.line, "col": op.col}
        return node

    def unary(self):
        if self.current().type == "OP" and self.current().value in ("-", "!"):
            op = self.current()
            self.pos += 1
            operand = self.unary()
            return {"kind": "UnaryOp", "op": op.value, "operand": operand, "line": op.line, "col": op.col}
        return self.primary()

    def primary(self):
        tok = self.current()
        if tok.type == "INT_LIT":
            self.pos += 1
            return {"kind": "Literal", "type": "rqm", "value": tok.value, "line": tok.line, "col": tok.col}
        if tok.type == "FLOAT_LIT":
            self.pos += 1
            return {"kind": "Literal", "type": "fasila", "value": tok.value, "line": tok.line, "col": tok.col}
        if tok.type == "BOOL_LIT":
            self.pos += 1
            return {"kind": "Literal", "type": "mantiq", "value": tok.value, "line": tok.line, "col": tok.col}
        if tok.type == "STR_LIT":
            self.pos += 1
            return {"kind": "Literal", "type": "klma", "value": tok.value, "line": tok.line, "col": tok.col}
        if tok.type == "IDENT":
            self.pos += 1
            return {"kind": "Ident", "name": tok.value, "line": tok.line, "col": tok.col}
        if tok.type == "SEP" and tok.value == "(":
            self.pos += 1
            expr = self.expression()
            self.expect("SEP", ")", context="expression")
            return expr

        self.errors.append(
            CompilerError("Syntax", f"Lazam expression walakin lqina '{tok.value}'", tok.line, tok.col)
        )
        # Consume unexpected tokens, but leave common delimiters for the
        # surrounding production to handle (for example the ')' in f(...)).
        if tok.type != "EOF" and not (tok.type == "SEP" and tok.value in (";", ")", "}", ",")):
            self.pos += 1
        return {"kind": "ErrorExpr", "line": tok.line, "col": tok.col}
