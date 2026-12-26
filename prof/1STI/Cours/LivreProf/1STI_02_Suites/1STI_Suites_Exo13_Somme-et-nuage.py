# 1STI2D - Suites numériques - Exercice 13
# Prix d'un forage : somme de termes (accumulateur) et nuage de points
# Le tracé utilise matplotlib (fourni avec EduPython, Anaconda, Capytale...)

def somme(n):
    s = 0                    # accumulateur
    u = 100                  # prix du premier mètre
    for k in range(n):
        s = s + u
        u = u + 20           # question 7 : u = 1.1*u
    return s

print(somme(3), somme(10), somme(11))

import matplotlib.pyplot as plt
N = []
P = []
for n in range(1, 13):
    N.append(n)
    P.append(somme(n))
plt.plot(N, P, "+")
plt.xlabel("nombre de mètres")
plt.ylabel("prix (€)")
plt.grid()
plt.show()
