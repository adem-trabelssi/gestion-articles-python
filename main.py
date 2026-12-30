"""Menu de gestion des articles."""
from api import recuperer_articles
from stockage import lire_articles, enregistrer_articles


def afficher_articles(articles):
    if not articles:
        print("Aucun article.")
    for article in articles:
        print(f"\n[{article['id']}] {article['titre']} ({article['source']})")
        print(article["contenu"])


def rechercher_articles(articles, mot):
    return [article for article in articles
            if mot.casefold() in article["titre"].casefold()]


def ajouter_article(articles, titre, contenu):
    if not titre.strip() or not contenu.strip():
        raise ValueError("Le titre et le contenu sont obligatoires.")
    # Les identifiants négatifs sont réservés aux articles locaux.
    identifiant = min([0] + [article["id"] for article in articles]) - 1
    return articles + [{"id": identifiant, "titre": titre.strip(),
                        "contenu": contenu.strip(), "source": "local"}]


def fusionner_articles(articles, nouveaux):
    # Garder les ajouts locaux et remplacer les articles API de même ID.
    par_id = {article["id"]: article for article in articles}
    for article in nouveaux:
        par_id[article["id"]] = article
    return list(par_id.values())


def main():
    try:
        articles = lire_articles()
    except RuntimeError as erreur:
        print(erreur)
        print("Corrigez le fichier JSON avant de relancer le programme.")
        return
    while True:
        print("\n--- Gestion des articles ---")
        print("1. Afficher les articles")
        print("2. Ajouter un article")
        print("3. Rechercher par titre")
        print("4. Compter les articles")
        print("5. Charger les articles depuis l'API")
        print("0. Quitter")
        try:
            choix = input("Votre choix : ").strip()
            if choix == "0":
                print("Au revoir.")
                break
            elif choix == "1":
                afficher_articles(articles)
            elif choix == "2":
                titre = input("Titre : ")
                contenu = input("Contenu : ")
                nouveaux = ajouter_article(articles, titre, contenu)
                enregistrer_articles(nouveaux)
                articles = nouveaux
                print("Article ajouté.")
            elif choix == "3":
                mot = input("Mot à rechercher : ").strip()
                if not mot:
                    print("Saisissez un mot non vide.")
                else:
                    resultat = rechercher_articles(articles, mot)
                    if resultat:
                        afficher_articles(resultat)
                    else:
                        print("Aucun article trouvé.")
            elif choix == "4":
                print(f"Nombre d'articles : {len(articles)}")
            elif choix == "5":
                recus = recuperer_articles()
                nouveaux = fusionner_articles(articles, recus)
                enregistrer_articles(nouveaux)
                articles = nouveaux
                print(f"{len(recus)} articles reçus de l'API.")
                afficher_articles(recus[:5])
                print("Aperçu des 5 premiers articles au maximum.")
            else:
                print("Choix invalide. Utilisez un numéro du menu.")
        except (RuntimeError, ValueError) as erreur:
            print("Erreur :", erreur)
        except (EOFError, KeyboardInterrupt):
            print("\nProgramme terminé.")
            break


if __name__ == "__main__":
    main()
