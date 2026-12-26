# Première EDS — Fonction exponentielle — Exercice 26 : méthode d'Euler
# exp' = exp et exp(0) = 1. On partage [0 ; 1] en n intervalles de longueur h = 1/n ;
# à chaque tour, on remplace la courbe par sa tangente.


def euler(n):
    h = 1 / n
    x = 0
    y = 1
    for i in range(n):
        y = y + h * y
        x = x + h
    return y


def pas_a_pas(n):
    """Affiche les valeurs de x et de y à chaque tour."""
    h = 1 / n
    x = 0
    y = 1
    print("départ : x =", x, " y =", y)
    for i in range(n):
        y = y + h * y
        x = x + h
        print("tour", i + 1, ": x =", round(x, 4), " y =", round(y, 4))


for n in [4, 10, 100, 1000, 10000]:
    print(n, round(euler(n), 4))

# pas_a_pas(4)
