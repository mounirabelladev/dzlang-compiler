DZLang – Language Specification

1. Introduction

DZLang is a mini-programming language designed as part of the Compilation project.

Its purpose is to demonstrate the main phases of compiler design:

* Lexical Analysis
* Syntax Analysis
* Semantic Analysis

DZLang uses simple keywords inspired by the Arabic language written in Latin characters.

2. Reserved Keywords

Keyword	Meaning
ahjez	Variable declaration
rqm	Integer type
fasila	Float type
mantiq	Boolean type
klma	String type
ida	If condition
wala	Else condition
madam	While loop
ekteb	Output
a9ra	Input
sah	True
ghalta	False

3. Data Types

DZLang supports four data types:

* rqm: Integer numbers.
* fasila: Floating-point numbers.
* mantiq: Boolean values.
* klma: Strings.

4. Variable Declaration

Variables are declared using the ahjez keyword.

Syntax:

ahjez identifier : type = value;

Examples:

ahjez age : rqm = 21;
ahjez price : fasila = 12.5;
ahjez active : mantiq = sah;
ahjez name : klma = "Ali";

5. Operators

Arithmetic Operators

+ Addition
- Subtraction
* Multiplication
/ Division

Comparison Operators

== Equal
!= Not equal
< Less than
> Greater than
<= Less than or equal
>= Greater than or equal

Logical / Unary Operator

! Logical negation.

6. Input and Output

Output

The ekteb keyword displays an expression.

ekteb(age);

Input

The a9ra keyword reads input into a variable.

a9ra(age);

7. Conditional Statements

DZLang uses ida for conditions and wala for the alternative branch.

ida (age >= 18) {
    ekteb("Adult");
} wala {
    ekteb("Minor");
}

8. Loops

The madam keyword represents a while loop.

ahjez i : rqm = 0;
madam (i < 5) {
    ekteb(i);
    i = i + 1;
}

9. Formal Grammar

The following grammar describes the main language constructs.

program       -> statement*
statement     -> declaration
               | assignment
               | output
               | input
               | if_statement
               | while_statement
declaration   -> "ahjez" IDENTIFIER ":" type
                 "=" expression ";"
assignment    -> IDENTIFIER "=" expression ";"
type          -> "rqm"
               | "fasila"
               | "mantiq"
               | "klma"
output        -> "ekteb" "(" expression ")" ";"
input         -> "a9ra" "(" IDENTIFIER ")" ";"
if_statement  -> "ida" "(" expression ")"
                 "{" statement* "}"
                 ("wala" "{" statement* "}")?
while_statement
              -> "madam" "(" expression ")"
                 "{" statement* "}"
expression    -> comparison
comparison    -> additive
                 (("==" | "!=" | "<" | ">" | "<=" | ">=")
                 additive)*
additive      -> term (("+" | "-") term)*
term          -> unary (("*" | "/") unary)*
unary         -> ("!" | "-") unary
               | primary
primary       -> NUMBER
               | STRING
               | BOOLEAN
               | IDENTIFIER
               | "(" expression ")"

10. Compiler Architecture

DZLang uses three main compiler phases:

1. Lexical Analysis: Converts source code into tokens and detects lexical errors.
2. Syntax Analysis: Checks whether the token sequence follows the language grammar.
3. Semantic Analysis: Checks declarations, variable usage, and type compatibility.

The web application provides an editor where users can write DZLang programs and inspect the analysis results.

11. Example Program

ahjez x : rqm = 10;
ahjez y : rqm = 20;
ahjez result : rqm = x + y;
ekteb(result);

This example demonstrates variable declarations, arithmetic expressions, and output.
