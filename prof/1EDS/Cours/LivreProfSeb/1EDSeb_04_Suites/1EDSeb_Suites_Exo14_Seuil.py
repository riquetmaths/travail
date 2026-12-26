# Nombre de tirages successifs de 3 boules sans remise parmi n : u(n) = n(n-1)(n-2)
# Plus petit entier n >= 3 tel que u(n) > s
def seuil(s):
    n = 3
    u = n * (n - 1) * (n - 2)
    while u <= s:
        n = n + 1
        u = n * (n - 1) * (n - 2)
    return n


print(seuil(1000000))
