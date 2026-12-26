# Suites arithmétiques et géométriques — exercice 18, question 5 (corrigé)
# Nombre de jours pour atteindre 1000 mm² de peau.
n = 0
v = 20
while v < 1000:
    v = 1.15 * v
    n = n + 1
print(n)
