"""
Exercice 6 — Listes : Nettoyage et transformation

Liste donnée:
["  Kinshasa", "lubumbashi  ", "GOMA", "  bUKaVu "]

Sortie attendue:
["Kinshasa", "Lubumbashi", "Goma", "Bukavu"]

Règles:
- strip()
- format titre (première lettre majuscule, reste minuscule)
  Indice: s.strip().lower().capitalize()
"""

from typing import List


def nettoyer_villes(villes: List[str]) -> List[str]:
    # TODO: créer une nouvelle liste et y mettre les versions nettoyées
    pass


def main() -> None:
    villes = ["  Kinshasa", "lubumbashi  ", "GOMA", "  bUKaVu "]
    # TODO: appeler nettoyer_villes(villes) et afficher le résultat
    pass


if __name__ == "__main__":
    main()
