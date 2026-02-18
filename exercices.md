# 10 exercices Python (à compléter)

Thèmes : **variables**, **conditions**, **boucles**, **fonctions**, **listes & dictionnaires**, **erreurs**, **modules**.

## Organisation
- `ex_01_facture.py` → Variables (facture)
- `ex_02_reduction.py` → Conditions (réduction)
- `ex_03_somme_pairs.py` → Boucles (somme des pairs)
- `ex_04_fizzbuzz.py` → Boucles + conditions (FizzBuzz)
- `ex_05_stats.py` → Fonctions (stats)
- `ex_06_nettoyage_villes.py` → Listes (nettoyage)
- `ex_07_minicaisse.py` → Dictionnaires (panier)
- `ex_08_lire_entier.py` → Erreurs (entrée robuste)
- `ex_09_division_securisee.py` → Erreurs + listes (division)
- `ex_10_password.py` → Modules (mot de passe)

---

## 1) Variables — Calcul de facture
**Objectif :** manipuler des variables numériques et des conversions.  
**Consigne :**
- Demande `prix_unitaire` (float), `quantite` (int), `tva` (pourcentage, ex: 16 pour 16%).
- Calcule : `sous_total`, `montant_tva`, `total`.
- Affiche un résumé formaté.

**Exemple :**  
Entrée: `prix_unitaire=2.5`, `quantite=4`, `tva=16`  
Sortie: `Sous-total: 10.00 | TVA: 1.60 | Total: 11.60`

---

## 2) Conditions — Éligibilité à une réduction
**Objectif :** `if / elif / else`.  
**Consigne :**
- Demande `age` et `statut` (ex: `"etudiant"`, `"senior"`, `"aucun"`).
- Règles :
  - Si `age < 12` → réduction 50%
  - Sinon si `statut == "etudiant"` → 20%
  - Sinon si `age >= 60` → 30%
  - Sinon → 0%

**Exemple :**  
Entrée: `age=22`, `statut=etudiant`  
Sortie: `Réduction: 20%`

---

## 3) Boucles — Somme des nombres pairs
**Objectif :** boucle `for`, filtrage.  
**Consigne :**
- Demande un entier `n` (>= 0).
- Calcule la somme de tous les **nombres pairs** entre `0` et `n` inclus.

**Exemple :**  
Entrée: `n=10`  
Sortie: `Somme des pairs = 30`

---

## 4) Boucles + Conditions — FizzBuzz personnalisé
**Objectif :** `for` + conditions imbriquées.  
**Consigne :**
- Affiche de `1` à `n`.
- Si multiple de 3 → `"Fizz"`
- Si multiple de 5 → `"Buzz"`
- Si multiple des deux → `"FizzBuzz"`
- Sinon → le nombre

**Exemple :**  
Entrée: `n=15`  
Sortie (fin): `... 13 14 FizzBuzz`

---

## 5) Fonctions — Statistiques simples
**Objectif :** écrire des fonctions réutilisables.  
**Consigne :**
Crée une fonction `stats(notes: list[float]) -> dict` qui renvoie :
- `min`, `max`, `moyenne` (arrondie à 2 décimales)

**Exemple :**  
Entrée: `[12, 15.5, 9, 20]`  
Sortie: `{"min": 9, "max": 20, "moyenne": 14.12}`

---

## 6) Listes — Nettoyage et transformation
**Objectif :** boucles + listes + strings.  
**Consigne :**
- Liste donnée : `["  Kinshasa", "lubumbashi  ", "GOMA", "  bUKaVu "]`
- Produis une nouvelle liste propre :
  - suppression espaces début/fin
  - mise en forme “Titre” (première lettre majuscule, reste minuscule)

**Résultat attendu :**  
`["Kinshasa", "Lubumbashi", "Goma", "Bukavu"]`

---

## 7) Dictionnaires — Mini-caisse (panier)
**Objectif :** manipuler `dict` + cumul.  
**Consigne :**
- Dictionnaire de prix : `prix = {"pain": 1000, "lait": 2500, "sucre": 1500}`
- Demande à l’utilisateur **3 achats** (produit + quantité).
- Calcule le total.
- Si le produit n’existe pas, affiche un message et **n’ajoute pas**.

---

## 8) Erreurs — Entrées utilisateur robustes
**Objectif :** `try/except`, validation.  
**Consigne :**
Écris une fonction `lire_entier(message)` qui :
- boucle tant que l’utilisateur ne donne pas un entier valide
- gère `ValueError`
- renvoie l’entier final

---

## 9) Erreurs + Listes — Division sécurisée
**Objectif :** exceptions `ZeroDivisionError`, `ValueError`.  
**Consigne :**
- Demande une liste de nombres (ex: via input `"10 5 0 2"`).
- Pour chaque nombre `x`, affiche `100 / x`.
- Si `x == 0`, affiche `Impossible (division par zéro)` et continue.
- Si un élément n’est pas un nombre, ignore-le avec un message.

---

## 10) Modules — Générateur de mot de passe
**Objectif :** importer et utiliser des modules.  
**Consigne :**
- Utilise `random` et `string`.
- Demande une longueur `L` (>= 8).
- Génère un mot de passe contenant au moins :
  - 1 majuscule
  - 1 minuscule
  - 1 chiffre
  - 1 caractère spécial
- Bonus : mélange le tout (`random.shuffle`) pour éviter un ordre prévisible.
