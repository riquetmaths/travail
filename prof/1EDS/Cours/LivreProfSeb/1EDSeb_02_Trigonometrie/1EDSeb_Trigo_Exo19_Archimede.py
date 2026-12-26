# 1EDSeb - Trigonométrie - Exercice 19
# Approximation de pi par la méthode d'Archimède :
# demi-périmètre d'un polygone régulier inscrit dans un cercle de rayon 1,
# en partant d'un hexagone et en doublant k fois le nombre de côtés.
from math import sqrt


def archimede(k):
    n = 6                                  # nombre de côtés
    c = 1                                  # longueur d'un côté
    for i in range(k):
        c = sqrt(2 - sqrt(4 - c**2))       # côté du polygone à 2n côtés
        n = 2 * n
    return n * c / 2


for k in range(5):
    print(k, 6 * 2**k, archimede(k))
