# Gestion des articles

Projet Python DS2 — Atelier de programmation, 1re année EEA.

Ce programme en console récupère des articles de démonstration via JSONPlaceholder, les conserve dans un fichier JSON et permet de les consulter et de les gérer localement.

## Prérequis

Python 3.9 ou plus récent. Aucune bibliothèque supplémentaire. Internet est nécessaire pour charger les articles de l'API.

## Lancement

Ouvrir un terminal dans le dossier du projet, puis lancer `python main.py` (ou `py main.py` sous Windows). Dans le menu, choisir 5 pour récupérer les articles, 1 pour les afficher, 2 pour ajouter un article local, 3 pour rechercher par titre, 4 pour compter et 0 pour quitter.

Le fichier articles.json contient au départ deux exemples locaux. Au chargement de l'API, les articles distants sont fusionnés par identifiant. Les ajouts locaux sont conservés. Les modifications sont enregistrées dans le fichier local uniquement.

## Organisation

- api.py : requête HTTP et validation de la réponse.
- stockage.py : lecture et écriture du JSON.
- main.py : menu, recherche, ajout et fusion.
- articles.json : données locales.
- test_projet.py : tests automatisés sans connexion.

## Tests

Lancer `python -m unittest -v`. Vérifier aussi le menu à la main et essayer un choix invalide. Si Internet est indisponible, l'option 5 affiche une erreur et le programme reste utilisable.

## API

Documentation : https://jsonplaceholder.typicode.com/ — route GET /posts. Service public de données fictives sans clé.

## Équipe

Étudiant indiqué : Adem Trabelsi. La première version a été préparée avec l'aide de ChatGPT / Codex. Voir la déclaration d'usage de l'IA.
