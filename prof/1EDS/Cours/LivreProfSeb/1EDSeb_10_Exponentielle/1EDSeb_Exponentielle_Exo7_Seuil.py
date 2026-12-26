# Première EDS — Fonction exponentielle — Exercice 7 : programme de seuil
# Suites de terme général exp(0,1 n) et exp(-0,1 n).
from math import exp


def seuil(S):
    """Plus petit entier n tel que exp(0,1 n) > S."""
    n = 0
    while exp(0.1 * n) <= S:
        n = n + 1
    return n


print(seuil(1000))


# Question 3 b : décommenter les lignes suivantes, puis compléter la condition.
# def seuil_bas(S):
#     """Plus petit entier n tel que exp(-0,1 n) <= S."""
#     n = 0
#     while ...:
#         n = n + 1
#     return n
#
# print(seuil_bas(0.0001))
