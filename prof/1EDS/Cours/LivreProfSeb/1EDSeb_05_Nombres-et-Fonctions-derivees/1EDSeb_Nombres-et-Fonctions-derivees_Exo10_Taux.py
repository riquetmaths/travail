# Taux d'accroissement de f(x) = x² entre a et a + h, pour h de plus en plus proche de 0
a = 1
for h in [-0.1, -0.01, -0.001, 0.001, 0.01, 0.1]:
    tau = ((a + h)**2 - a**2) / h
    print(h, tau)
