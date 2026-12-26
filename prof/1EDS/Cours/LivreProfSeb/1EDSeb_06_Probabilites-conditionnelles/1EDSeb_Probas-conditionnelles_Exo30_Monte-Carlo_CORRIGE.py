# 1EDSeb - Probabilités conditionnelles, exercice 30 : méthode de Monte-Carlo
from random import random


def monte_carlo(n):
    """Estimation de l'aire sous la parabole d'équation y = x**2, entre 0 et 1."""
    s = 0
    for i in range(n):
        x = random()
        y = random()
        if y <= x**2:
            s = s + 1
    return s / n


def estimation_pi(n):
    """Estimation de pi avec le quart de disque de rayon 1, d'aire pi / 4."""
    s = 0
    for i in range(n):
        x = random()
        y = random()
        if x**2 + y**2 <= 1:
            s = s + 1
    return 4 * s / n


print("Aire sous la parabole :", monte_carlo(100000))
print("Valeur approchée de pi :", estimation_pi(100000))
