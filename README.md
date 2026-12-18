# DZLang — Mini Interactive Compiler

DZLang est un mini-langage inspiré de la darija algérienne. L'application web exécute les trois phases d'analyse du compilateur : lexicale, syntaxique et sémantique. Elle affiche les tokens, leurs positions, les erreurs et la table des symboles.

## Syntaxe rapide

```dzlang
ahjez age : rqm = 21;
ahjez nom : klma = "Yacine";
ekteb("Salam " + nom);
ida (age >= 18) {
    ekteb("Kbir");
} wala {
    ekteb("Sghir");
}
```

Types : `rqm`, `fasila`, `mantiq`, `klma`.

Instructions : `ahjez`, `ekteb`, `a9ra`, `ida`, `wala`, `madam`.

Booléens : `sah`, `ghalta`.

Déclaration : `ahjez nom : type = valeur;`

## Lancement local

Python 3.10+ recommandé.

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Ouvre `http://127.0.0.1:5000` dans le navigateur.

## Docker

```bash
docker build -t dzlang .
docker run --rm -p 5000:5000 dzlang
```

Puis ouvre `http://localhost:5000`.

## Tests

```bash
python -m unittest discover -s tests -v
```

Le projet réalise l'analyse du code source et le signalement des erreurs conformément au sujet. Il ne s'agit pas encore d'un interpréteur qui exécute les instructions.
