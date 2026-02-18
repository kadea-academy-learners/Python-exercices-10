"""
Exercice 10 — Modules : Générateur de mot de passe

- Importer random et string
- Demander une longueur L (>= 8)
- Générer un mot de passe contenant au moins:
  - 1 majuscule
  - 1 minuscule
  - 1 chiffre
  - 1 caractère spécial
- Bonus: mélanger l'ordre (random.shuffle)

Astuce:
- Utiliser string.ascii_lowercase, string.ascii_uppercase, string.digits
- Définir une chaîne de caractères spéciaux (ex: "!@#$%&*_-+")
"""

import random
import string


def generer_mot_de_passe(longueur: int) -> str:
    # TODO:
    # 1) valider longueur (>= 8) sinon lever ValueError
    # 2) choisir au moins 1 caractère de chaque catégorie
    # 3) compléter avec des caractères au hasard jusqu'à longueur
    # 4) mélanger la liste puis join()
    pass


def main() -> None:
    # TODO: demander L avec une saisie robuste (tu peux réutiliser lire_entier de l'exo 8)
    # TODO: appeler generer_mot_de_passe(L) et afficher
    pass


if __name__ == "__main__":
    main()
