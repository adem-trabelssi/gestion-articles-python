"""Lecture et écriture du fichier JSON local."""
import json
from pathlib import Path

FICHIER = Path(__file__).with_name("articles.json")


def lire_articles():
    if not FICHIER.exists():
        return []
    try:
        with FICHIER.open(encoding="utf-8") as fichier:
            articles = json.load(fichier)
    except (OSError, ValueError) as erreur:
        raise RuntimeError("Lecture du fichier impossible : " + str(erreur)) from erreur
    if not isinstance(articles, list):
        raise RuntimeError("Le fichier doit contenir une liste.")
    ids = set()
    for article in articles:
        if (not isinstance(article, dict)
                or type(article.get("id")) is not int
                or article["id"] in ids
                or not isinstance(article.get("titre"), str)
                or not isinstance(article.get("contenu"), str)
                or article.get("source") not in ("api", "local")):
            raise RuntimeError("Le fichier contient un article invalide ou un ID en double.")
        ids.add(article["id"])
    return articles


def enregistrer_articles(articles):
    # Remplacer le fichier seulement après une écriture réussie.
    temporaire = FICHIER.with_suffix(".tmp")
    try:
        with temporaire.open("w", encoding="utf-8") as fichier:
            json.dump(articles, fichier, ensure_ascii=False, indent=2)
        temporaire.replace(FICHIER)
    except OSError as erreur:
        raise RuntimeError("Enregistrement impossible : " + str(erreur)) from erreur
