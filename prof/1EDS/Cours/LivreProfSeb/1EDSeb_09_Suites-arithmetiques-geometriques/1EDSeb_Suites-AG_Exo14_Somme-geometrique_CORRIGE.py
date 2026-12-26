# Suites arithmétiques et géométriques — exercice 14, question 5 (corrigé)
# Somme u_0 + u_1 + ... + u_n d'une suite géométrique de raison q.


def somme_geom(u0, q, n):
    u = u0
    s = u
    for k in range(n):
        u = q * u
        s = s + u
    return s


print(somme_geom(3, -2, 6))
