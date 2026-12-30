"""Tests locaux : python -m unittest -v"""
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from urllib.error import URLError

import api
import main
import stockage


class TestsArticles(unittest.TestCase):
    def test_ajout_et_recherche(self):
        articles = main.ajouter_article([], "Bonjour", "Texte")
        self.assertEqual(articles[0]["id"], -1)
        self.assertEqual(len(main.rechercher_articles(articles, "BON")), 1)
        with self.assertRaises(ValueError):
            main.ajouter_article(articles, " ", "Texte")

    def test_fusion(self):
        local = main.ajouter_article([], "Local", "Texte")
        distant = {"id": 1, "titre": "API", "contenu": "Texte", "source": "api"}
        resultat = main.fusionner_articles(local, [distant, distant])
        self.assertEqual(len(resultat), 2)

    def test_stockage(self):
        with tempfile.TemporaryDirectory() as dossier:
            chemin = Path(dossier) / "articles.json"
            with patch.object(stockage, "FICHIER", chemin):
                self.assertEqual(stockage.lire_articles(), [])
                articles = main.ajouter_article([], "Été", "Texte")
                stockage.enregistrer_articles(articles)
                self.assertEqual(stockage.lire_articles(), articles)
                chemin.write_text("{", encoding="utf-8")
                with self.assertRaises(RuntimeError):
                    stockage.lire_articles()

    def test_api(self):
        donnees = [{"id": 1, "title": "Titre", "body": "Texte"}]
        with patch.object(api, "urlopen", return_value=io.StringIO(json.dumps(donnees))):
            self.assertEqual(api.recuperer_articles()[0]["titre"], "Titre")
        with patch.object(api, "urlopen", side_effect=URLError("hors ligne")):
            with self.assertRaises(RuntimeError):
                api.recuperer_articles()


if __name__ == "__main__":
    unittest.main()
