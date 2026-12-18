from dataclasses import asdict
from flask import Flask, render_template, request, jsonify
from compiler.lexer import Lexer
from compiler.parser import Parser
from compiler.semantic import SemanticAnalyzer

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 256 * 1024  # 256 KB source limit

DEFAULT_CODE = '''// Program b DZLang (Darija ta3 dzayer)
ahjez x : rqm = 0;
ahjez limit : rqm = 5;
ahjez souma : fasila = 19.5;
ahjez ism : klma = "Yacine";
ahjez active : mantiq = sah;

ekteb("Salam " + ism);

madam (x < limit) {
    x = x + 1;
    ekteb(x);
}

ida (souma >= 10.0) {
    ekteb("Kmelna khoya!");
} wala {
    ekteb("Mazal chwiya");
}
'''

@app.route("/", methods=["GET"])
def index():
    return render_template("index.html", default_code=DEFAULT_CODE)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "application": "DZLang"})

@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json(silent=True) or {}
    source = data.get("code", "")
    if not isinstance(source, str):
        return jsonify({"message": "Le code source doit être un texte."}), 400
    if len(source) > 200_000:
        return jsonify({"message": "Le code dépasse la limite de 200 000 caractères."}), 413

    lexer = Lexer(source)
    tokens, lex_errors = lexer.tokenize()
    syn_errors, sem_errors, symbols = [], [], {}

    if not lex_errors:
        parser = Parser(tokens)
        ast, syn_errors = parser.parse()
        if not syn_errors:
            semantic = SemanticAnalyzer()
            sem_errors, symbols = semantic.analyze(ast)

    errors = lex_errors + syn_errors + sem_errors
    return jsonify({
        "tokens": [asdict(t) for t in tokens if t.type != "EOF"],
        "lexical_valid": not lex_errors,
        "syntax_valid": not lex_errors and not syn_errors,
        "semantic_valid": not errors,
        "symbols": symbols,
        "errors": [asdict(e) for e in errors],
        "summary": {
            "token_count": sum(1 for t in tokens if t.type != "EOF"),
            "lexical_errors": len(lex_errors),
            "syntax_errors": len(syn_errors),
            "semantic_errors": len(sem_errors),
        },
    })

@app.errorhandler(413)
def too_large(_error):
    return jsonify({"message": "Le code source est trop volumineux."}), 413

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
