from dataclasses import dataclass
from typing import List

KEYWORDS = {
    "ahjez", "rqm", "fasila", "mantiq", "klma",
    "ida", "wala", "madam", "ekteb", "a9ra",
    "sah", "ghalta"
}

TWO_CHAR_OPS = {"==", "!=", "<=", ">="}
ONE_CHAR_OPS = {"+", "-", "*", "/", "<", ">", "=", "!"}
SEPARATORS = {";", ":", "(", ")", "{", "}"}


@dataclass
class Token:
    type: str
    value: str
    line: int
    col: int


@dataclass
class CompilerError:
    phase: str
    message: str
    line: int
    col: int


class Lexer:
    """Convert DZLang source text into tokens while keeping source positions."""

    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.col = 1
        self.tokens: List[Token] = []
        self.errors: List[CompilerError] = []

    def current(self) -> str:
        return self.source[self.pos] if self.pos < len(self.source) else ""

    def peek(self, offset: int = 1) -> str:
        idx = self.pos + offset
        return self.source[idx] if idx < len(self.source) else ""

    def advance(self) -> str:
        ch = self.current()
        if not ch:
            return ""
        self.pos += 1
        if ch == "\n":
            self.line += 1
            self.col = 1
        else:
            self.col += 1
        return ch

    def add_error(self, message: str, line: int, col: int):
        self.errors.append(CompilerError("Lexical", message, line, col))

    def tokenize(self):
        while self.current():
            ch = self.current()
            start_line, start_col = self.line, self.col

            # Ignore spaces and line breaks.
            if ch.isspace():
                self.advance()
                continue

            # Single-line comments: // comment
            if ch == "/" and self.peek() == "/":
                while self.current() and self.current() != "\n":
                    self.advance()
                continue

            # String literals. Supported escapes: \", \\, \n, \t.
            if ch == '"':
                self.advance()
                chars = []
                closed = False
                while self.current():
                    c = self.current()
                    if c == '"':
                        self.advance()
                        closed = True
                        break
                    if c == "\n":
                        self.add_error("Klma (string) ma tsakretch", start_line, start_col)
                        break
                    if c == "\\":
                        self.advance()
                        escaped = self.current()
                        if not escaped:
                            break
                        self.advance()
                        escapes = {'n': '\n', 't': '\t', '"': '"', '\\': '\\'}
                        if escaped in escapes:
                            chars.append(escapes[escaped])
                        else:
                            self.add_error(
                                f"Escape sequence ma ma3roufach '\\{escaped}'",
                                self.line, max(1, self.col - 2)
                            )
                            chars.append(escaped)
                        continue
                    chars.append(self.advance())

                if not closed and self.current() == "":
                    # Avoid reporting twice if the string ended at a newline.
                    if not self.errors or not (
                        self.errors[-1].line == start_line
                        and self.errors[-1].col == start_col
                        and "string" in self.errors[-1].message
                    ):
                        self.add_error("Klma (string) ma tsakretch", start_line, start_col)
                self.tokens.append(Token("STR_LIT", "".join(chars), start_line, start_col))
                continue

            # Identifiers and reserved words.
            if ch.isalpha() or ch == "_":
                ident = []
                while self.current() and (self.current().isalnum() or self.current() == "_"):
                    ident.append(self.advance())
                word = "".join(ident)
                if word in ("sah", "ghalta"):
                    token_type = "BOOL_LIT"
                elif word in KEYWORDS:
                    token_type = "KEYWORD"
                else:
                    token_type = "IDENT"
                self.tokens.append(Token(token_type, word, start_line, start_col))
                continue

            # Numeric literals. A number cannot contain more than one dot or
            # be immediately followed by identifier characters.
            if ch.isdigit():
                number = []
                dot_count = 0
                while self.current() and (self.current().isdigit() or self.current() == "."):
                    c = self.advance()
                    if c == ".":
                        dot_count += 1
                    number.append(c)
                malformed = dot_count > 1 or number[-1] == "."
                if self.current() and (self.current().isalpha() or self.current() == "_"):
                    malformed = True
                    while self.current() and (self.current().isalnum() or self.current() == "_"):
                        number.append(self.advance())
                lexeme = "".join(number)
                if malformed:
                    self.add_error(f"Raqm ghalat '{lexeme}'", start_line, start_col)
                    self.tokens.append(Token("INVALID", lexeme, start_line, start_col))
                else:
                    self.tokens.append(Token("FLOAT_LIT" if dot_count else "INT_LIT", lexeme, start_line, start_col))
                continue

            two = ch + self.peek()
            if two in TWO_CHAR_OPS:
                self.advance()
                self.advance()
                self.tokens.append(Token("OP", two, start_line, start_col))
                continue

            if ch in ONE_CHAR_OPS:
                self.advance()
                self.tokens.append(Token("OP", ch, start_line, start_col))
                continue

            if ch in SEPARATORS:
                self.advance()
                self.tokens.append(Token("SEP", ch, start_line, start_col))
                continue

            bad = self.advance()
            self.add_error(f"Caractère machi ma3rouf '{bad}'", start_line, start_col)
            self.tokens.append(Token("INVALID", bad, start_line, start_col))

        self.tokens.append(Token("EOF", "EOF", self.line, self.col))
        return self.tokens, self.errors
