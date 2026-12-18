from typing import Dict, List, Optional, Any
from compiler.lexer import CompilerError


class SemanticAnalyzer:
    def __init__(self):
        self.scopes: List[Dict[str, str]] = [{}]
        self.errors: List[CompilerError] = []

    def push_scope(self):
        self.scopes.append({})

    def pop_scope(self):
        self.scopes.pop()

    def declare(self, name: str, var_type: str, line: int, col: int):
        if name in self.scopes[-1]:
            self.errors.append(
                CompilerError("Semantic", f"Variable '{name}' rahi deja déclarée", line, col)
            )
            return
        self.scopes[-1][name] = var_type

    def lookup(self, name: str) -> Optional[str]:
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        return None

    def error(self, msg: str, line: int, col: int):
        self.errors.append(CompilerError("Semantic", msg, line, col))

    def analyze(self, ast: Dict[str, Any]):
        for stmt in ast.get("body", []):
            self.visit_stmt(stmt)
        return self.errors, self.scopes[0]

    def visit_stmt(self, node: Optional[Dict[str, Any]]):
        if not node:
            return
        kind = node.get("kind")

        if kind == "VarDecl":
            var_type = node.get("var_type")
            init = node.get("init")
            if init and var_type:
                expr_type = self.visit_expr(init)
                if expr_type and not self._compatible(var_type, expr_type):
                    self.error(
                        f"Ma tqderch tdir '{expr_type}' f variable '{node['name']}' men no3 '{var_type}'",
                        node["line"], node["col"]
                    )
            if var_type:
                self.declare(node["name"], var_type, node["line"], node["col"])

        elif kind == "AssignStmt":
            var_type = self.lookup(node["name"])
            expr_type = self.visit_expr(node.get("value"))
            if var_type is None:
                self.error(f"Variable '{node['name']}' machi déclarée", node["line"], node["col"])
            elif expr_type and not self._compatible(var_type, expr_type):
                self.error(
                    f"Type ghalat: ma tqderch tdir '{expr_type}' f '{node['name']}' ('{var_type}')",
                    node["line"], node["col"]
                )

        elif kind == "IfStmt":
            cond_type = self.visit_expr(node.get("cond"))
            if cond_type and cond_type != "mantiq":
                self.error(f"Chart f 'ida' lazam ykoun 'mantiq', machi '{cond_type}'", node["line"], node["col"])
            self.visit_stmt(node.get("then"))
            if node.get("else"):
                self.visit_stmt(node.get("else"))

        elif kind == "WhileStmt":
            cond_type = self.visit_expr(node.get("cond"))
            if cond_type and cond_type != "mantiq":
                self.error(f"Chart f 'madam' lazam ykoun 'mantiq', machi '{cond_type}'", node["line"], node["col"])
            self.visit_stmt(node.get("body"))

        elif kind == "PrintStmt":
            self.visit_expr(node.get("expr"))

        elif kind == "ReadStmt":
            if self.lookup(node["name"]) is None:
                self.error(f"Variable '{node['name']}' machi déclarée f 'a9ra'", node["line"], node["col"])

        elif kind == "Block":
            self.push_scope()
            for s in node.get("body", []):
                self.visit_stmt(s)
            self.pop_scope()

    def visit_expr(self, node: Optional[Dict[str, Any]]) -> Optional[str]:
        if not node:
            return None
        kind = node.get("kind")

        if kind == "Literal":
            return node.get("type")

        if kind == "Ident":
            t = self.lookup(node["name"])
            if t is None:
                self.error(f"Variable '{node['name']}' machi déclarée", node["line"], node["col"])
            return t

        if kind == "UnaryOp":
            op = node["op"]
            t = self.visit_expr(node.get("operand"))
            if not t:
                return None
            if op == "-":
                if t in ("rqm", "fasila"):
                    return t
                self.error(f"Opérateur '-' ma yemchich m3a '{t}'", node["line"], node["col"])
                return None
            if op == "!":
                if t == "mantiq":
                    return "mantiq"
                self.error(f"Opérateur '!' ma yemchich m3a '{t}'", node["line"], node["col"])
                return None

        if kind == "BinaryOp":
            op = node["op"]
            left_t = self.visit_expr(node.get("left"))
            right_t = self.visit_expr(node.get("right"))
            if not left_t or not right_t:
                return None

            if op in ("+", "-", "*", "/"):
                if op == "+" and left_t == "klma" and right_t == "klma":
                    return "klma"
                if left_t in ("rqm", "fasila") and right_t in ("rqm", "fasila"):
                    return "fasila" if "fasila" in (left_t, right_t) else "rqm"
                self.error(
                    f"Opération ghalta '{left_t} {op} {right_t}'",
                    node["line"], node["col"]
                )
                return None

            if op in ("<", "<=", ">", ">="):
                if left_t in ("rqm", "fasila") and right_t in ("rqm", "fasila"):
                    return "mantiq"
                self.error(
                    f"Comparaison ghalta '{left_t} {op} {right_t}'",
                    node["line"], node["col"]
                )
                return None

            if op in ("==", "!="):
                if left_t == right_t or ({left_t, right_t} == {"rqm", "fasila"}):
                    return "mantiq"
                self.error(
                    f"Ma tqderch tqaren bin '{left_t}' w '{right_t}' b '{op}'",
                    node["line"], node["col"]
                )
                return None

        return None

    @staticmethod
    def _compatible(target: str, actual: str) -> bool:
        if target == actual:
            return True
        if target == "fasila" and actual == "rqm":
            return True
        return False
