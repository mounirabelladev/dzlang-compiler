TEST_CASES = {
    "valid_program": """
ahjez x : rqm = 10;
ahjez y : fasila = 2.5;
ahjez flag : mantiq = x < 20;
ahjez msg : klma = "ok";
a9ra(x);
ida (flag) {
    ekteb(x + y);
} wala {
    ekteb(msg);
}
madam (x > 0) {
    x = x - 1;
}
""",
    "lexical_error": """
ahjez x : rqm = 12.3.4;
ahjez bad : klma = "ma tsakretch;
ahjez sym : rqm = @;
""",
    "syntax_error": """
ahjez x : rqm = 5
ida (x > 0 {
    ekteb(x);
}
""",
    "semantic_error": """
ahjez x : rqm = "machirqm";
y = y + 1;
ida (x) {
    ekteb(z);
}
"""
}
