# Suite u(0) = 5 et u(n+1) = 2u(n) + 3 : calcul du terme de rang n
def terme(n):
    u = 5
    for k in range(n):
        u = 2*u + 3
    return u


print(terme(3))
