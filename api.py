"""Accès aux articles de JSONPlaceholder."""
import json
from urllib.error import HTTPError, URLError
from urllib.request import urlopen

URL = "https://jsonplaceholder.typicode.com/posts"


def recuperer_articles():
    """Retourne les articles de l'API ou signale une erreur lisible."""
    try:
        with urlopen(URL, timeout=10) as reponse:
            articles = json.load(reponse)
    except (HTTPError, URLError, TimeoutError, OSError, ValueError) as erreur:
        raise RuntimeError("Impossible de lire l'API : " + str(erreur)) from erreur
    if not isinstance(articles, list):
        raise RuntimeError("Format inattendu de la réponse API.")
    resultat = []
    for article in articles:
        if (not isinstance(article, dict)
                or type(article.get("id")) is not int
                or article["id"] <= 0
                or not isinstance(article.get("title"), str)
                or not isinstance(article.get("body"), str)):
            raise RuntimeError("Un article reçu est invalide.")
        resultat.append({"id": article["id"], "titre": article["title"],
                         "contenu": article["body"], "source": "api"})
    return resultat
