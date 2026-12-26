# 1EDSeb - Variables aléatoires, exercice 14 : tirages sans remise, supprimer un élément d'une liste
from random import randint


def tirage(n):
    """Liste des n numéros tirés sans remise parmi 1, 2, 3, 4, 5 (n <= 5)."""
    L = [1, 2, 3, 4, 5]
    T = []
    for k in range(n):
        i = randint(0, len(L) - 1)
        T.append(L[i])
        del L[i]
    return T


print(tirage(3))
