# 1STI2D - Variables aléatoires, exercice 6
# Calcul d'une espérance avec un accumulateur


def esperance(X, P):
    """X : liste des valeurs ; P : liste des probabilités, dans le même ordre"""
    E = 0
    for i in range(len(X)):
        E = E + X[i]*P[i]
    return E


print(esperance([0, 1, 2], [0.5, 0.3, 0.2]))
