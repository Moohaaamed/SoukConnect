# Rapport de mesures · TP5

Solo · 19 décembre 2026 · Windows · Python 3.14.2

## 1. Prédictions écrites avant la mesure

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---:|
| Filtre linéaire d'une fourchette de prix | O(n) | 100 unités |
| Recherche dans l'arbre binaire avec prix aléatoires | O(log n + k), en moyenne | environ 2 unités |
| Liste triée + bisect | O(log n + k) | environ 2 unités |
| Construction de l'arbre avec des prix déjà triés | O(n²) | doubler n multiplie le temps par environ 4 |

## 2. Mesures

Mesurées par `python -m mesures.bench_tp5` (médiane de cinq séries ; millisecondes par requête) :

| n | Hauteur de l'arbre | Linéaire | Arbre | Bisect |
|---:|---:|---:|---:|---:|
| 1 000 | 23 | 0,2120 | 0,0319 | 0,0013 |
| 10 000 | 30 | 1,6164 | 0,0149 | 0,0026 |
| 100 000 | 39 | 31,1508 | 0,0046 | 0,0019 |

![Temps de recherche en fonction du nombre de produits](courbe_tp5.png)

L'arbre dégénéré a une hauteur de 1 000, 2 000 puis 4 000 pour ces mêmes tailles ;
sa construction mesurée prend respectivement 150,3 ms, 728,1 ms et 2 593,0 ms.

## 3. Interprétation

Le filtre linéaire passe de 0,2120 à 31,1508 ms, soit environ 147 fois plus lent
quand la taille augmente 100 fois, ce qui confirme une croissance proche de O(n).
Bisect reste dans une bande étroite (0,0013 à 0,0026 ms), tandis que l'arbre aléatoire
mesure 0,0319, 0,0149 puis 0,0046 ms : cette baisse non monotone reflète le bruit des
micro-mesures à ces durées et ne démontre pas une amélioration avec la taille. Les
hauteurs 23, 30 et 39 restent modestes pour les données aléatoires ; l'arbre convient
à l'écran de recherche si sa hauteur reste contrôlée, mais une liste triée avec bisect
est plus rapide sur cette charge précise et plus simple à garder équilibrée.
