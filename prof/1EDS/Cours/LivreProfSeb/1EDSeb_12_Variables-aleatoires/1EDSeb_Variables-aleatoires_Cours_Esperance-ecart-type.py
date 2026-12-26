# 1EDSeb - Variables aléatoires, cours (exemple 5) : espérance, variance et écart type
# x : liste des valeurs prises ; p : liste des probabilités correspondantes


def esperance(x, p):
    E = 0
    for i in range(len(x)):
        E = E + p[i] * x[i]
    return E


def variance(x, p):
    # formule de König-Huygens : V(X) = E(X²) - (E(X))²
    carres = [a**2 for a in x]
    return esperance(carres, p) - esperance(x, p)**2


def ecart_type(x, p):
    return variance(x, p)**0.5


def pas_a_pas(x, p):
    """Affiche le tableau d'exécution de la fonction esperance."""
    E = 0
    print("avant la boucle : E =", E)
    for i in range(len(x)):
        E = E + p[i] * x[i]
        print("i =", i, "  p[i] * x[i] =", round(p[i] * x[i], 3), "  E =", round(E, 3))


# Exemple du cours : urne de 14 boules
x = [-1, 5, 10]
p = [9/14, 3/14, 2/14]
print("Somme des probabilités :", sum(p))
pas_a_pas(x, p)
print("Espérance :", round(esperance(x, p), 2))
print("Variance :", round(variance(x, p), 2))
print("Écart type :", round(ecart_type(x, p), 2))
