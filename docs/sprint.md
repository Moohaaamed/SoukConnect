# Sprint du TP7

## Objectif du sprint

Livrer la recherche de produits par mots-cles (US-33), sans distinction d'accents ni de casse.

## Backlog du sprint

| US | Titre | Points | Developpeur | Relecteur binome | Relecteur croise | Branche | PR | Etat |
|---|---|---:|---|---|---|---|---|---|
| US-33 | Recherche par mots-cles | 3 | Mohamed Ait Hammadi (@moohaaamed) | Aucun (solo) | Aucun disponible | feature/us-33-recherche | #9 | Fusionnee |

Projet realise seul. Aucun pair n'etait disponible pour une approbation humaine. L'auto-revue est documentee sans etre presentee comme revue croisee. Quality Gate Sonar non configuree.

## Definition of Done

Tests verts (un par scenario) ; lint propre ; CI verte ; IA.md a jour. Revue par un pair et Quality Gate Sonar indisponibles dans ce depot solo.

## Daily

| Membre | Hier / depuis le debut | Aujourd'hui / d'ici la fin | Blocage |
|---|---|---|---|
| Mohamed | TP1-TP6 livres | US-33 implementee et fusionnee | Travail individuel, aucun relecteur |

## Retrospective

| Commencer | Arreter | Continuer |
|---|---|---|
| Preciser la disponibilite des relecteurs des la planification | Compter l'auto-revue comme approbation | Commits atomiques et CI avant fusion |

Indicateur DORA du sprint : 3 fusions PR sur main pendant cette execution (PR #8 preparation, PR #9 US-33, et PR retrospective presente incluse au releve).

## Exercice de conflit

L'exercice a ete simule localement avec deux modifications concurrentes du README, puis resolu en gardant la story US-33. Aucun code US-34 Favoris n'est declare livre, car il faudrait une seconde contribution reelle pour effectuer l'exercice en binome.
