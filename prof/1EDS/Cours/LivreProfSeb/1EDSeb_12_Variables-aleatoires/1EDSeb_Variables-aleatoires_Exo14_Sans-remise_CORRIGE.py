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


def frequence(N):
    """Fréquence des sommes égales à 6 sur N tirages de deux boules."""
    c = 0
    for k in range(N):
        T = tirage(2)
        if T[0] + T[1] == 6:
            c = c + 1
    return c / N


print(tirage(3))
print("Fréquence de la somme 6 :", frequence(100000))
