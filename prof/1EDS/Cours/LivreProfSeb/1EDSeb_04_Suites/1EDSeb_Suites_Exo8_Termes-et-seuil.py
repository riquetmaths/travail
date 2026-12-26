# Suite v(0) = 0 et v(n+1) = v(n)/2 + 2
def terme(n):
    v = 0
    for k in range(n):
        v = v / 2 + 2
    return v


def liste_termes(n):
    v = 0
    liste = [v]
    for k in range(n):
        v = v / 2 + 2
        liste.append(v)
    return liste


print(terme(3))
print(liste_termes(3))

# Premier rang n tel que v(n) > 3,9
n = 0
v = 0
while v <= 3.9:
    v = v / 2 + 2
    n = n + 1
print(n)
