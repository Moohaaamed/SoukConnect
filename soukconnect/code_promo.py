"""Codes promotionnels appliqués aux commandes SoukConnect."""

from __future__ import annotations

import re
from datetime import date
from decimal import Decimal

from soukconnect.outils import arrondir


class CodePromoInvalide(ValueError):
    """Le code ne s'applique pas à cette commande à cette date."""


class CodePromo:
    """Un pourcentage de remise à appliquer au sous-total."""

    def __init__(
        self,
        code: str,
        pourcentage: int,
        expire_le: date | None = None,
        montant_minimum: Decimal | None = None,
    ):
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
        self.expire_le = expire_le
        if montant_minimum is not None and (
            not isinstance(montant_minimum, Decimal) or montant_minimum < 0
        ):
            raise ValueError("Le montant minimum doit être un Decimal positif ou nul")
        self.montant_minimum = montant_minimum

    def remise(self, sous_total: Decimal, aujourd_hui: date) -> Decimal:
        if self.expire_le is not None and aujourd_hui > self.expire_le:
            raise CodePromoInvalide("Code promo expir\u00e9")
        if self.montant_minimum is not None and sous_total < self.montant_minimum:
            raise CodePromoInvalide("Le montant minimum d'achat n'est pas atteint")
        return arrondir(sous_total * Decimal(self.pourcentage) / Decimal("100"))


class RemiseCodePromo:
    """Adapte un code promo à l'interface PolitiqueRemise des commandes."""

    def __init__(self, code: CodePromo, aujourd_hui: date):
        self._code = code
        self._aujourd_hui = aujourd_hui

    def appliquer(self, montant: Decimal) -> Decimal:
        return montant - self._code.remise(montant, self._aujourd_hui)
