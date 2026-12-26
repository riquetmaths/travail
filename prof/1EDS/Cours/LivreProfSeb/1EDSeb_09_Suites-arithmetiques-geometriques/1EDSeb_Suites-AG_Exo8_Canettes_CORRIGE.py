# Suites arithmétiques et géométriques — exercice 8 (corrigé)
# Nombre de rangées complètes réalisables avec k canettes.


def rangees(k):
    n = 0
    total = 0
    while total + n + 1 <= k:
        n = n + 1
        total = total + n
    return n


print(rangees(91), rangees(92))
