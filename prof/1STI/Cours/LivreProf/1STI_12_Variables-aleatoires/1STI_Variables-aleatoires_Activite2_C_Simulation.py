# 1STI2D - Variables aléatoires, activité 2, partie C
# Fréquence des pièces défectueuses dans un échantillon simulé de n pièces
from random import random


def frequence(n):
    c = 0                      # compteur des pièces défectueuses
    for k in range(n):
        if random() < 0.2:     # la pièce est défectueuse
            c = c + 1
    return c/n


print("10 pièces :", frequence(10))
print("50 pièces :", frequence(50))
print("800 pièces :", frequence(800))
