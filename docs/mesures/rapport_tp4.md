# Mesures de performance · TP4

Mesures prises localement le 19 décembre 2026 avec le script
`python -m mesures.mesure_tp4`. Les médianes sont en millisecondes ; elles
peuvent varier selon la machine et sa charge.

| Nombre d'éléments | Recherche linéaire | Index par SKU | Vider `list` avec `pop(0)` | Vider `deque` avec `popleft()` |
|---:|---:|---:|---:|---:|
| 1 000 | 0,06059 | 0,00036 | 0,32390 | 0,15980 |
| 10 000 | 1,10047 | 0,00026 | 9,58760 | 0,58870 |
| 100 000 | 15,24941 | 0,00014 | 1 162,98700 | 7,01790 |

La recherche par dictionnaire reste pratiquement constante sur ces tailles,
tandis que la recherche linéaire augmente avec le nombre de produits. Vider
une liste en retirant toujours son premier élément devient très coûteux,
car les éléments restants sont décalés à chaque retrait. `deque.popleft()`
évite ces décalages. Les mesures confirment les ordres de grandeur prédits,
même si les temps exacts ne suivent pas une proportion parfaite à petite taille.
