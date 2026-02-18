"""
Exercice 2 — Conditions : Éligibilité à une réduction

Règles:
- Si age < 12 -> 50%
- Sinon si statut == "etudiant" -> 20%
- Sinon si age >= 60 -> 30%
- Sinon -> 0%

But:
- Lire age (int) + statut (str)
- Calculer le taux de réduction (int)
- Afficher "Réduction: X%"
"""

def calculer_reduction(age: int, statut: str) -> int:
    # TODO: implémenter les conditions (if/elif/else)
    # retourne un entier (0, 20, 30, 50)
    pass


def main() -> None:
    # TODO: lire age
    # TODO: lire statut (mettre en minuscules, ex: statut.strip().lower())
    # TODO: appeler calculer_reduction
    # TODO: afficher
    pass


if __name__ == "__main__":
    main()
