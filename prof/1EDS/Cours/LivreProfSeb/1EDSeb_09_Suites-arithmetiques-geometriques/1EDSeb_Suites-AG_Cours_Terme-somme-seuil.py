# Suites arithmétiques et géométriques — cours, partie III
# Terme de rang n, somme de u_0 à u_n, premier rang tel que u_n >= L.
# Suite arithmétique de premier terme 2 et de raison 3.
# Suite géométrique de raison q : remplacer « u = u + 3 » par « u = q * u ».


def terme(n):
    u = 2
    for k in range(n):
        u = u + 3
    return u


def somme(n):
    u = 2
    s = u
    for k in range(n):
        u = u + 3
        s = s + u
    return s


def seuil(L):
    n = 0
    u = 2
    while u < L:
        u = u + 3
        n = n + 1
    return n


print(terme(4), somme(4), seuil(12))
