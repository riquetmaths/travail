# 1STI2D - Dérivation - Exercice 4
# Taux de variation de f entre a et a + h, pour h de plus en plus proche de 0

def f(x):
    return x**2

def taux(a, h):
    return (f(a + h) - f(a)) / h

for h in [1, 0.1, 0.01, 0.001]:
    print(h, taux(3, h))
