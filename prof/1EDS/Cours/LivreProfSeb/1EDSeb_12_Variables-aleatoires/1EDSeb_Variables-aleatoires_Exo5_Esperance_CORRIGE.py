# 1EDSeb - Variables aléatoires, exercice 5 : espérance et écart type du gain
# G : liste des gains possibles ; P : liste des probabilités correspondantes


def Espjeu():
    G = [-20, 0, 50]
    P = [6/16, 8/16, 2/16]
    E = 0
    for k in range(3):
        E = E + P[k] * G[k]
    return E


def ecartypejeu():
    G = [-20, 0, 50]
    P = [6/16, 8/16, 2/16]
    E = Espjeu()
    V = 0
    for k in range(3):
        V = V + P[k] * (G[k] - E)**2
    return V**0.5


print(Espjeu())
print(ecartypejeu())
