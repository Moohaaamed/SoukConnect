"""Recherche multi-mots dans les produits, insensible aux accents et à la casse."""

from __future__ import annotations

import re
import unicodedata

from soukconnect.produit import Produit

_MOTS_VIDES = set(
    [
        "a",
        "au",
        "aux",
        "avec",
        "ce",
        "ces",
        "cet",
        "cette",
        "dans",
        "de",
        "des",
        "du",
        "en",
        "et",
        "la",
        "le",
        "les",
        "par",
        "pour",
        "un",
        "une",
        "d",
        "l",
    ]
)


def sans_accents(texte: str) -> str:
    """ "Théière en cuivre" devient "Theiere en cuivre"."""
    decompose = unicodedata.normalize("NFD", texte)
    return "".join(c for c in decompose if unicodedata.category(c) != "Mn")


def mots_normalises(texte: str) -> list[str]:
    """Découpe en mots minuscules ASCII, après suppression des accents."""
    return re.findall(r"[a-z0-9]+", sans_accents(texte).lower())


class IndexTexte:
    """Index inversé SKU→produit et mot→SKUs pour une recherche AND."""

    def __init__(self) -> None:
        self._produits: dict[str, Produit] = {}
        self._index: dict[str, set[str]] = {}

    def indexer(self, produit: Produit) -> None:
        self._produits[produit.sku] = produit
        for mot in set(mots_normalises(produit.nom)) - _MOTS_VIDES:
            self._index.setdefault(mot, set()).add(produit.sku)

    def rechercher(self, requete: str) -> list[Produit]:
        termes = list(
            dict.fromkeys(mot for mot in mots_normalises(requete) if mot not in _MOTS_VIDES)
        )
        if not termes:
            return []
        correspondances = self._index.get(termes[0], set()).copy()
        for terme in termes[1:]:
            correspondances.intersection_update(self._index.get(terme, set()))
            if not correspondances:
                return []
        return sorted(
            (self._produits[sku] for sku in correspondances),
            key=lambda produit: (sans_accents(produit.nom).lower(), produit.sku),
        )
