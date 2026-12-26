# Étude de fonction, TP : la méthode de Newton (corrigé)

# E. Équation x**3 + x - 3 = 0
def f(x):
    return x**3 + x - 3

def derivee(x):
    return 3*x**2 + 1

x = 2
for n in range(5):
    x = x - f(x)/derivee(x)
    print(n + 1, x)

# E. d) S'arrêter dès que |f(x)| < 10**(-9)
x = 2
while abs(f(x)) >= 1e-9:
    x = x - f(x)/derivee(x)
print("x**3 + x - 3 = 0 :", x)

# F. Équation x**2 - 2 = 0 : valeur approchée de la racine carrée de 2
def f(x):
    return x**2 - 2

def derivee(x):
    return 2*x

x = 2
while abs(f(x)) >= 1e-9:
    x = x - f(x)/derivee(x)
print("x**2 - 2 = 0 :", x)

# G. Équation x**3 + 2*x - 5 = 0
def f(x):
    return x**3 + 2*x - 5

def derivee(x):
    return 3*x**2 + 2

x = 2
while abs(f(x)) >= 1e-9:
    x = x - f(x)/derivee(x)
print("x**3 + 2*x - 5 = 0 :", x)
print("encadrement vérifié :", f(1.328268) < 0 < f(1.328269))
