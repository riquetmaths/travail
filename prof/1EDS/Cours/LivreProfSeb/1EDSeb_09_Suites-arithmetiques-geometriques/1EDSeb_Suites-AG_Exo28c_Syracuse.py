# Suites arithmétiques et géométriques — exercice 28, question 3
# Compléter les pointillés : liste des m + 1 premiers termes, à partir de a >= 1.


def syracuse(a, m):
    u = a
    L = [u]
    for k in range(m):
        if u % 2 == 0:
            u = ...
        else:
            u = ...
        L.append(u)
    return L


print(syracuse(6, 8))
