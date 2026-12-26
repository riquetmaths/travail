# 1STI2D - Fonctions polynômes de degré 2 - Exercice 13
# Valeur approchée d'une solution de h(t) = 0 par balayage

def h(t):
    return -5*t**2 + 7*t + 2

def balayage(a, pas):
    t = a
    while h(t) > 0:          # le ballon est encore au-dessus du sol
        t = t + pas
    return round(t - pas, 3), round(t, 3)

print(balayage(1, 0.1))
print(balayage(1, 0.01))
print(balayage(1.64, 0.001))
