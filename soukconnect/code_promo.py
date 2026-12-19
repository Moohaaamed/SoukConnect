"""Codes promotionnels appliqués aux commandes SoukConnect."""

from __future__ import annotations

from datetime import date
from decimal import Decimal


class CodePromo:
    """Un pourcentage de remise à appliquer au sous-total."""

    def __init__(self, code: str, pourcentage: int):
        self.code = code
        self.pourcentage = pourcentage

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        del aujourd_hui
        return sous_total * Decimal(self.pourcentage) / Decimal("100")
