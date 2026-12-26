# 1STI2D - Fonctions trigonométriques - Exercice 12
# Somme des trois tensions d'une installation triphasée, à onze instants d'une période (20 ms)

from math import cos, pi

def u(t, phi):
    return 325 * cos(100 * pi * t + phi)

for k in range(11):
    t = k * 0.002
    s = u(t, 0) + u(t, -2*pi/3) + u(t, 2*pi/3)
    print(round(t, 3), round(abs(s), 6))
