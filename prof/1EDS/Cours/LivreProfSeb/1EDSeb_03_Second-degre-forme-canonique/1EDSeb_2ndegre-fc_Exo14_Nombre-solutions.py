# Nombre de solutions réelles de l'équation ax² + bx + c = 0 (a non nul)
def nombre_solutions(a, b, c):
    delta = b**2 - 4*a*c
    if delta < 0:
        return 0
    elif delta == 0:
        return 1
    else:
        return 2


print(nombre_solutions(1, -5, 6))
print(nombre_solutions(1, 2, 1))
print(nombre_solutions(1, 1, 1))
