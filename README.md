# SoukConnect

Plateforme SaaS de vente en ligne pour les coopÃ©ratives d'artisans marocains.
Projet fil rouge du module M114 Â· DÃ©veloppement web et gÃ©nie logiciel (INNIA, Settat).

## Binome (projet individuel)

| Nom | Compte GitHub | RÃ´le |
|---|---|---|
| Ã€ complÃ©ter | [@Moohaaamed](https://github.com/Moohaaamed) | pilote et dÃ©veloppeur |

Projet rÃ©alisÃ© seul pour le moment ; les Ã©tapes de revue croisÃ©e nÃ©cessitent un relecteur rÃ©el.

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

## Structure du dÃ©pÃ´t

```text
soukconnect/   code de l'application (paquet Python)
tests/         tests automatisÃ©s (pytest)
web/           pages web et interface du TP8
docs/          conception, mesures et documentation
mesures/       scripts de mesure de performance (TP4, TP5)
IA.md          journal d'utilisation de l'IA
```

## Avancement

- [x] TP1 Â· Environnement et Git (travail local)
- [x] TP2 Â· ModÃ¨le objet (intÃ©grÃ© localement)
- [x] TP3 Â· HÃ©ritage et interfaces (intÃ©grÃ© localement)
- [x] TP4 Â· Structures linÃ©aires et mesures (intÃ©grÃ© localement)
- [x] TP5 Â· Arbres et complexitÃ© (intÃ©grÃ© localement)
- [x] TP6 Â· Tests et qualitÃ©
- [ ] TP7 Â· Travail collaboratif
- [ ] TP8 Â· API web et volet IA

