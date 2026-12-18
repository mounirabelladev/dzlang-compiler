DZLang – Application Architecture

1. Overview

DZLang is a web-based mini compiler developed using Python and Flask.

The application allows users to write source code and analyze it through three compiler phases.

2. System Architecture

The system is composed of the following components:

A. Frontend

* HTML
* CSS
* JavaScript
* Source code editor
* Analyze button
* Results and errors display

B. Backend

* Python
* Flask
* Application routes
* Compiler execution controller

C. Compiler Components

1. Lexer

* Reads the source code.
* Identifies tokens.
* Detects lexical errors.
* Tracks line and column positions.

2. Parser

* Receives tokens from the Lexer.
* Checks syntax according to the grammar.
* Reports syntax errors.

3. Semantic Analyzer

* Checks variable declarations.
* Detects undeclared variables.
* Checks data type compatibility.
* Reports semantic errors.

3. Compilation Workflow

The application follows this sequence:

1. User enters DZLang source code.
2. Frontend sends the code to Flask.
3. Lexer performs lexical analysis.
4. Parser performs syntax analysis if lexical analysis succeeds.
5. Semantic Analyzer runs if syntax analysis succeeds.
6. Backend returns the results in JSON format.
7. Frontend displays tokens, symbols, errors, and analysis status.

4. Project Structure

dzlang-compiler/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── Procfile
├── render.yaml
├── README.md
├── LANGUAGE_SPEC.md
├── ARCHITECTURE.md
│
├── compiler/
│   ├── __init__.py
│   ├── lexer.py
│   ├── parser.py
│   └── semantic.py
│
├── templates/
│   └── index.html
│
└── tests/
    ├── sample_programs.py
    └── test_compiler.py

5. Deployment

The application is deployed using Render.

Docker is used to build a container image for the application.

GitHub stores the source code and runs the Docker build workflow.

6. Conclusion

The architecture separates the user interface, web backend, and compiler phases, making the application easier to maintain and extend.
