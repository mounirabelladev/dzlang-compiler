UNIVERSITÉ AKLI MOHAND OULHADJ – BOUIRA

Faculté des Sciences Exactes

Département d’Informatique

Module : Compilation

PROJET DE COMPILATION

Conception et réalisation d’un mini-compilateur : DZLang

Réalisé par :

* Abella Mounir
* Arab Adbelghani

Encadré par :

* A. Hasnaoui

Année universitaire : 2026/2027

⸻

1. Introduction

Dans le cadre du module Compilation, ce projet consiste à concevoir et réaliser un mini-compilateur pour un langage de programmation appelé DZLang.

L’objectif principal est de comprendre les différentes étapes du processus de compilation, notamment l’analyse lexicale, l’analyse syntaxique et l’analyse sémantique.

Le projet propose également une interface web permettant à l’utilisateur d’écrire un programme DZLang, de lancer son analyse et de consulter les résultats ainsi que les éventuelles erreurs détectées.

2. Présentation du langage DZLang

DZLang est un langage de programmation simplifié conçu dans le cadre de ce projet.

Il prend en charge les fonctionnalités suivantes :

* Déclaration des variables.
* Types de données : entier, réel, booléen et chaîne de caractères.
* Opérations arithmétiques.
* Opérations de comparaison.
* Instructions d’entrée et de sortie.
* Structures conditionnelles ida et wala.
* Boucle madam.

2.1. Mots réservés

Mot réservé	Description
ahjez	Déclaration d’une variable
rqm	Type entier
fasila	Type réel
mantiq	Type booléen
klma	Type chaîne de caractères
ida	Condition IF
wala	Condition ELSE
madam	Boucle WHILE
ekteb	Affichage
a9ra	Lecture
sah	Valeur TRUE
ghalta	Valeur FALSE

2.2. Types de données

Le langage DZLang prend en charge quatre types de données :

* rqm : nombres entiers.
* fasila : nombres réels.
* mantiq : valeurs booléennes.
* klma : chaînes de caractères.

2.3. Exemple de programme DZLang

ahjez x : rqm = 10;
ahjez y : rqm = 20;
ahjez resultat : rqm = x + y;
ekteb(resultat);

Ce programme déclare trois variables, effectue une opération arithmétique et affiche le résultat.

3. Architecture générale du projet

Le projet est développé en Python avec le framework Flask pour la partie serveur.

L’application est organisée en plusieurs composants :

* Interface utilisateur : permet d’écrire et d’analyser les programmes.
* Lexer : effectue l’analyse lexicale.
* Parser : vérifie la structure syntaxique.
* Semantic Analyzer : vérifie la cohérence sémantique.
* Application Flask : assure la communication entre l’interface et les composants du compilateur.

4. Les phases de compilation

4.1. Analyse lexicale (Lexer)

L’analyse lexicale constitue la première étape du compilateur.

Son rôle est de lire le programme source et de le décomposer en unités lexicales appelées Tokens.

Le Lexer reconnaît notamment :

* Les mots réservés.
* Les identificateurs.
* Les constantes numériques.
* Les chaînes de caractères.
* Les opérateurs.
* Les séparateurs.

Il détecte également les erreurs lexicales et fournit leur position dans le programme, notamment la ligne et la colonne.

4.2. Analyse syntaxique (Parser)

L’analyse syntaxique vérifie si le programme respecte les règles grammaticales du langage DZLang.

Elle utilise les Tokens générés par l’analyse lexicale pour vérifier la structure des instructions.

Elle permet notamment de détecter :

* Les points-virgules manquants.
* Les parenthèses incorrectes.
* Les accolades manquantes ou non correspondantes.
* Les expressions syntaxiquement invalides.

4.3. Analyse sémantique (Semantic Analyzer)

L’analyse sémantique vérifie la cohérence du programme.

Elle permet notamment de détecter :

* L’utilisation de variables non déclarées.
* Les incompatibilités entre les types de données.
* Les opérations invalides.
* Les erreurs liées aux déclarations et aux affectations.

Elle fournit également des informations sur les symboles et les variables déclarées.

5. Interface utilisateur

L’application dispose d’une interface web permettant à l’utilisateur d’interagir avec le compilateur.

Ses principales fonctionnalités sont :

* Un éditeur pour écrire le code source.
* Un bouton pour lancer l’analyse.
* Un affichage des Tokens.
* Un affichage des erreurs détectées.
* Des résultats pour les différentes phases d’analyse.
* Un tableau des symboles.

L’interface est conçue pour être simple à utiliser et adaptée aux différents appareils, notamment les téléphones et les ordinateurs.

6. Tests et validation

Des tests ont été réalisés afin de vérifier le fonctionnement des différents composants.

La suite de tests automatisés comprend 11 tests couvrant plusieurs situations :

* Programmes valides.
* Erreurs lexicales.
* Erreurs syntaxiques.
* Erreurs sémantiques.
* Nombres mal formés.
* Chaînes de caractères avec caractères d’échappement.
* Priorité des opérateurs.
* Points-virgules manquants.
* Accolades manquantes ou incorrectes.

Les 11 tests automatisés ont été exécutés avec succès.

Des essais supplémentaires ont également été effectués sur la version déployée en ligne, notamment avec un programme valide et un cas d’utilisation d’une variable non déclarée.

7. Déploiement et outils utilisés

Les technologies et outils utilisés dans ce projet sont :

Technologie	Utilisation
Python	Développement du compilateur
Flask	Développement de l’application web
HTML / CSS / JavaScript	Interface utilisateur
GitHub	Gestion et hébergement du code source
Render	Déploiement de l’application web
Docker	Conteneurisation du projet
GitHub Actions	Vérification de la construction de l’image Docker

L’application a été déployée sur Render et testée en ligne.

Une configuration Docker a également été ajoutée au projet. La construction de l’image Docker a été vérifiée avec succès via GitHub Actions.

8. Structure du projet

dzlang-compiler/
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
├── tests/
│   ├── sample_programs.py
│   └── test_compiler.py
│
├── app.py
├── requirements.txt
├── Dockerfile
├── Procfile
├── render.yaml
├── README.md
├── LANGUAGE_SPEC.md
├── ARCHITECTURE.md
└── RAPPORT_TECHNIQUE.md

9. Conclusion

Ce projet nous a permis de mettre en pratique les concepts fondamentaux du module Compilation à travers la conception et la réalisation d’un mini-compilateur.

La réalisation de DZLang nous a permis de comprendre le rôle des différentes phases de compilation et leur interaction.

Le projet dispose également d’une interface web et d’une version déployée en ligne, ce qui facilite son utilisation et sa démonstration.

Ce travail constitue une expérience pratique dans la conception d’un langage de programmation et dans le développement d’un compilateur.
