# Prédictions · TP4

| Besoin de SoukConnect | Structure choisie | Opération dominante | Complexité prédite |
|---|---|---|---|
| Annuler la dernière modification du panier | Pile (`list`) | Empiler / dépiler l'action la plus récente | O(1) amorti |
| Préparer les commandes dans l'ordre d'arrivée | File (`deque`) | Ajouter à la fin, retirer en tête | O(1) |
| Retrouver un produit par sa référence (SKU) | Dictionnaire indexé par SKU | Recherche par clé | O(1) moyen |
| Retirer le premier élément d'une liste Python (`list.pop(0)`) | Liste dynamique | Décaler les éléments restants | O(n) |

Pour une recherche linéaire dans une liste non triée, passer de 1 000 à 100 000
produits devrait demander environ 100 fois plus de comparaisons dans le pire cas.

Ces prédictions sont théoriques ; les mesures réelles figurent dans
[`rapport_tp4.md`](rapport_tp4.md).
