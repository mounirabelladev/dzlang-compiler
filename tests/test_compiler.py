import unittest

from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer
from tests.sample_programs import TEST_CASES


class DZLangCompilerTests(unittest.TestCase):
    def analyze(self, source):
        tokens, lexical_errors = Lexer(source).tokenize()
        if lexical_errors:
            return tokens, lexical_errors, [], []
        ast, syntax_errors = Parser(tokens).parse()
        if syntax_errors:
            return tokens, lexical_errors, syntax_errors, []
        semantic_errors, _ = SemanticAnalyzer().analyze(ast)
        return tokens, lexical_errors, syntax_errors, semantic_errors

    def test_valid_sample(self):
        _, lex, syn, sem = self.analyze(TEST_CASES["valid_program"])
        self.assertEqual((len(lex), len(syn), len(sem)), (0, 0, 0))

    def test_lexical_sample_is_detected(self):
        _, lex, _, _ = self.analyze(TEST_CASES["lexical_error"])
        self.assertGreaterEqual(len(lex), 2)

    def test_syntax_sample_is_detected(self):
        _, lex, syn, _ = self.analyze(TEST_CASES["syntax_error"])
        self.assertEqual(len(lex), 0)
        self.assertGreater(len(syn), 0)

    def test_semantic_sample_is_detected(self):
        _, lex, syn, sem = self.analyze(TEST_CASES["semantic_error"])
        self.assertEqual((len(lex), len(syn)), (0, 0))
        self.assertGreater(len(sem), 0)

    def test_invalid_number_with_letters(self):
        _, lex, _, _ = self.analyze("ahjez x : rqm = 12abc;")
        self.assertTrue(any("12abc" in error.message for error in lex))

    def test_string_escape(self):
        tokens, lex, _, _ = self.analyze('ahjez s : klma = "hello\\nworld";')
        self.assertEqual(len(lex), 0)
        string_token = next(token for token in tokens if token.type == "STR_LIT")
        self.assertEqual(string_token.value, "hello\nworld")

    def test_operator_precedence(self):
        source = "ahjez x : rqm = 1 + 2 * 3;"
        tokens, lex = Lexer(source).tokenize()
        self.assertEqual(len(lex), 0)
        ast, errors = Parser(tokens).parse()
        self.assertEqual(len(errors), 0)
        expr = ast["body"][0]["init"]
        self.assertEqual(expr["op"], "+")
        self.assertEqual(expr["right"]["op"], "*")

    def test_missing_semicolon_is_reported(self):
        tokens, lex = Lexer("ahjez x : rqm = 1").tokenize()
        self.assertEqual(len(lex), 0)
        _, errors = Parser(tokens).parse()
        self.assertTrue(any(";" in error.message for error in errors))

    def test_unmatched_closing_brace_does_not_stall(self):
        tokens, lex = Lexer("}").tokenize()
        self.assertEqual(len(lex), 0)
        _, errors = Parser(tokens).parse()
        self.assertGreater(len(errors), 0)

    def test_invalid_expression_token_is_reported(self):
        tokens, lex = Lexer("ahjez x : rqm = ;").tokenize()
        self.assertEqual(len(lex), 0)
        _, errors = Parser(tokens).parse()
        self.assertTrue(any("expression" in error.message for error in errors))

    def test_missing_block_closing_brace_is_reported(self):
        source = "ida (sah) { ahjez x : rqm = 1;"
        tokens, lex = Lexer(source).tokenize()
        self.assertEqual(len(lex), 0)
        _, errors = Parser(tokens).parse()
        self.assertTrue(any("}" in error.message for error in errors))


if __name__ == "__main__":
    unittest.main()
