# 1STI2D - Primitives - Cours, partie III
# Méthode d'Euler : valeurs approchées de la primitive de t -> 1/t qui s'annule en 1

def f(t):
    return 1 / t

def euler(t, y, h, fin):
    points = [(t, y)]
    while t < fin - h / 2:
        y = y + h * f(t)
        t = t + h
        points.append((t, y))
    return points

for t, y in euler(1, 0, 0.5, 5):
    print(round(t, 2), round(y, 3))
