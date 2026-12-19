"""Alertes de stock bas, notifiees apres paiement d'une commande."""

from __future__ import annotations

from dataclasses import dataclass

from soukconnect.commande import Commande
from soukconnect.produit import ProduitEnStock


@dataclass(frozen=True)
class Alerte:
    cooperative: str
    sku: str
    stock_restant: int


class AlerteStock:
    def __init__(self, seuil: int = 5) -> None:
        if seuil < 0:
            raise ValueError("Le seuil doit etre positif ou nul")
        self.seuil = seuil
        self.alertes: list[Alerte] = []

    def sur_commande_payee(self, commande: Commande) -> None:
        for ligne in commande.lignes:
            produit = ligne.produit
            if isinstance(produit, ProduitEnStock) and produit.stock < self.seuil:
                nom = produit.cooperative.nom if produit.cooperative else ""
                alerte = Alerte(nom, produit.sku, produit.stock)
                if alerte not in self.alertes:
                    self.alertes.append(alerte)
