# Journal de bord

## Répartition
ChatGPT / Codex a proposé et préparé la première version du code et des documents. Les membres doivent compléter leurs noms et leurs contributions réelles après les essais.

## Difficultés rencontrées
- Connexion à l'API : le premier essai a renvoyé « getaddrinfo failed » dans l'environnement de préparation. Après un nouvel essai avec accès réseau, 100 articles ont été reçus.
- Tests Python : la commande Python locale ne lançait pas d'interpréteur. Une version portable officielle a permis d'exécuter les 4 tests avec succès.
- Saisie invalide : un choix 9 a été testé. Le menu a affiché un message puis a continué. La recherche et le comptage ont également été vérifiés.

## Choix techniques
Nous avons retenu JSON pour conserver des articles structurés. Le programme est séparé en modules pour faciliter la lecture. JSONPlaceholder fournit des données de démonstration accessibles sans clé.

## Avec plus de temps
On pourrait ajouter la modification et la suppression des articles locaux.
