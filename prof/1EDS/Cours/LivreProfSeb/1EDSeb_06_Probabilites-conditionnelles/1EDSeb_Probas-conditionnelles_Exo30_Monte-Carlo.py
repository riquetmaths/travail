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


print(monte_carlo(100000))
