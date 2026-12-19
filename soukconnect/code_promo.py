"""Codes promotionnels appliqués aux commandes SoukConnect."""

from __future__ import annotations

import re
from datetime import date
from decimal import Decimal

from soukconnect.outils import arrondir


class CodePromo:
    """Un pourcentage de remise à appliquer au sous-total."""

    def __init__(self, code: str, pourcentage: int):
        code_normalise = code.strip().upper()
        if not re.fullmatch(r"[A-Z0-9]{3,20}", code_normalise):
            raise ValueError("Le code doit contenir 3 à 20 lettres ou chiffres")
        if (
            isinstance(pourcentage, bool)
            or not isinstance(pourcentage, int)
            or not 1 <= pourcentage <= 50
        ):
            raise ValueError("Le pourcentage doit être un entier entre 1 et 50")
        self.code = code_normalise
        self.pourcentage = pourcentage

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        del aujourd_hui
        return arrondir(sous_total * Decimal(self.pourcentage) / Decimal("100"))
