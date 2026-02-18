"""
Exercice 7 — Dictionnaires : Mini-caisse (panier)

prix = {"pain": 1000, "lait": 2500, "sucre": 1500}

- Demander 3 achats (produit + quantité)
- Si produit inconnu: message + ne pas compter
- Calculer total
"""

from typing import Dict


def main() -> None:
    prix: Dict[str, int] = {"pain": 1000, "lait": 2500, "sucre": 1500}
    total = 0

    # TODO: faire une boucle 3 fois
    # TODO: lire une ligne du type "pain 2"
    # TODO: extraire produit + quantite (int)
    # TODO: vérifier si produit dans prix
    # TODO: si oui total += prix[produit] * quantite
    # TODO: sinon afficher un message
    # TODO: afficher total à la fin
    pass


if __name__ == "__main__":
    main()
