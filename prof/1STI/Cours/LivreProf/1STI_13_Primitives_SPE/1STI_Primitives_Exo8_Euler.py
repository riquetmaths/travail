# 1STI2D - Primitives - Exercice 8
# Méthode d'Euler : valeur approchée de y(2), avec y' = 1 / (1 + t²) et y(0) = 0

def f(t):
    return 1 / (1 + t**2)

def euler(t, y, h, fin):
    while t < fin - h / 2:
        y = y + h * f(t)
        t = t + h
    return y

for h in [0.5, 0.1, 0.01, 0.001]:
    print(h, round(euler(0, 0, h, 2), 4))
