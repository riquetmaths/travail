# 1STI2D - Variables aléatoires, cours, partie IV
# Simulation de N échantillons de taille n d'une loi de Bernoulli de paramètre p
from random import random
from math import sqrt
import matplotlib.pyplot as plt


def frequence(n, p):
    """Fréquence des 1 dans un échantillon de taille n"""
    c = 0
    for k in range(n):
        if random() < p:
            c = c + 1
    return c/n


def ecart_type(L):
    """Écart-type des nombres de la liste L"""
    m = sum(L)/len(L)
    return sqrt(sum([(x - m)**2 for x in L])/len(L))


def pourcentage(L, p, d):
    """Pourcentage des nombres de L situés à une distance de p inférieure ou égale à d"""
    c = 0
    for x in L:
        if abs(x - p) <= d:
            c = c + 1
    return 100*c/len(L)


# Valeurs à modifier
N = 300
n = 100
p = 0.5

L = [frequence(n, p) for i in range(N)]
s = ecart_type(L)
print("écart-type s =", round(s, 4), "   1/racine(n) =", round(1/sqrt(n), 4))
for j in [1, 2, 3]:
    print("à moins de", j, "s de p :", round(pourcentage(L, p, j*s), 1), "%")

# Nuage de points (à gauche) et histogramme (à droite)
plt.subplot(1, 2, 1)
plt.plot(range(1, N + 1), L, ".")
plt.axhline(p, color="red")
plt.ylim(0, 1)
plt.xlabel("numéro de l'échantillon")
plt.ylabel("fréquence des 1")
plt.subplot(1, 2, 2)
plt.hist(L, bins=15, edgecolor="black")
plt.xlabel("fréquence des 1")
plt.ylabel("effectif")
plt.tight_layout()
plt.show()
