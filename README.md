# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Binome (projet individuel)

| Nom | Compte GitHub | Rôle |
|---|---|---|
| Mohamed Ait Hammadi | [@moohaaamed](https://github.com/moohaaamed) | pilote et développeur |

Projet réalisé seul pour le moment ; les étapes de revue croisée nécessitent un relecteur réel.

## Installer le projet

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Lancer les tests

```powershell
python -m pytest
ruff check .
```

## Structure du dépôt

```text
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisés (pytest)
web/           pages web et interface du TP8
docs/          conception, mesures et documentation
mesures/       scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 · Environnement et Git (travail local)
- [x] TP2 · Modèle objet (intégré localement)
- [x] TP3 · Héritage et interfaces (intégré localement)
- [x] TP4 · Structures linéaires et mesures (intégré localement)
- [x] TP5 · Arbres et complexité (intégré localement)
- [x] TP6 · Tests et qualité
- [x] TP7 · Travail collaboratif (US-33, projet individuel)
- [ ] TP8 · API web et volet IA
