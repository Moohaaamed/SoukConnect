# Grille de revue de code (TP7)

Règle de bienveillance : on commente le code, jamais la personne. On propose plutôt qu'on impose.

| Critère | Questions à se poser | OK / �? revoir | Commentaire |
|---|---|---|---|
| Lisibilité | Noms explicites ? Fonctions courtes ? PEP 8 respecté ? | | |
| Correction | Cas limites traités ? Erreurs gérées par des exceptions métier ? Besoin de la user story couvert ? | | |
| Conception | Une responsabilité par classe ? Couches respectées (pas de règle métier dans l'API) ? Pas de duplication ? | | |
| Sécurité | Entrées validées ? Aucun secret dans le code ? | | |
| Tests | Un test par scénario Gherkin ? Tests lisibles (AAA) ? CI et Quality Gate vertes ? | | |

## Relecture par l'IA (3e relecteur)

- Ce que l'IA a signalé et que nous avions vu : �?�
- Ce que l'IA a signalé et que nous n'avions pas vu : �?�
- Ce que nous avons vu et que l'IA a manqué : �?�
- Remarques de l'IA rejetées, et pourquoi : �?�

## Auto-revue US-33 (projet individuel)

Aucun relecteur humain n'est disponible ; cette auto-revue n'est pas une approbation de pair.

| Critere | Etat | Commentaire |
|---|---|---|
| Lisibilite | OK | Fonctions de normalisation separees et noms explicites. |
| Correction | OK | Recherche AND, accentuation, casse, mots vides et requete sans terme couverts. |
| Conception | OK | L'index ne modifie pas les produits ; il stocke des references par SKU. |
| Securite | OK | Entree de recherche reste une chaine de texte, sans execution. |
| Tests | OK | 4 tests US-33, suite locale 156 tests ; CI PR #9 a verifier. |

