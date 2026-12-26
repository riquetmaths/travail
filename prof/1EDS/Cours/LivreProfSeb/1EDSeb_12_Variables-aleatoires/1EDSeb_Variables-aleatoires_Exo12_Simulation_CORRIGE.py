# 1EDSeb - Variables aléatoires, exercice 12 : simuler le jeu de l'urne (exemples du cours)
from random import randint


def gain():
    b = randint(1, 14)
    if b <= 9:
        return -1
    elif b <= 12:
        return 5
    else:
        return 10


def moyenne(n):
    s = 0
    for k in range(n):
        s = s + gain()
    return s / n


def proportion(N, n):
    """Proportion des N moyennes dont la distance à E(X) est au plus 2 sigma / racine(n)."""
    d = 2 * 4.10 / n**0.5
    c = 0
    for k in range(N):
        if abs(moyenne(n) - 13/7) <= d:
            c = c + 1
    return c / N


print(moyenne(1000))
print(proportion(500, 400))
