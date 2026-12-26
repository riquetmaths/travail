# 1STI2D - Statistiques à deux variables - Exercice 10
# Droite des moindres carrés sur des données réelles
# Données : moyennes annuelles de CO2 mesurées à l'observatoire de Mauna Loa (Hawaï), en ppm.
# Laboratoire NOAA GML, https://gml.noaa.gov/ccgg/trends/ (fichier téléchargé le 23 décembre 2026).

from pathlib import Path

ICI = Path(__file__).parent              # dossier du programme

def lire(nom):
    annees, co2 = [], []
    with open(nom) as fichier:
        lignes = fichier.readlines()
    for ligne in lignes[1:]:              # sans la ligne de titres
        a, c = ligne.split(";")
        annees.append(int(a))
        co2.append(float(c.replace(",", ".")))
    return annees, co2

def moyenne(L):
    s = 0
    for v in L:
        s = s + v
    return s / len(L)

def ajustement(X, Y):
    mx, my = moyenne(X), moyenne(Y)
    n, d = 0, 0
    for i in range(len(X)):
        n = n + (X[i] - mx) * (Y[i] - my)
        d = d + (X[i] - mx)**2
    a = n / d
    return a, my - a * mx

annees, co2 = lire(ICI / "1STI_Statistiques-deux-variables_Exos10-11_CO2.csv")
X, Y = [], []
for i in range(len(annees)):
    if annees[i] >= 2000:
        X.append(annees[i] - 2000)
        Y.append(co2[i])
a, b = ajustement(X, Y)
print(round(a, 2), round(b, 1))

for annee in [2015, 2030]:
    print(annee, round(a * (annee - 2000) + b, 1))

# La même étude avec les années 1959 à 1979 seulement
X, Y = [], []
for i in range(len(annees)):
    if annees[i] <= 1979:
        X.append(annees[i] - 2000)
        Y.append(co2[i])
a, b = ajustement(X, Y)
print(round(a, 2), round(b, 1))
print("prévision pour 2025 :", round(a * 25 + b, 1), " mesure :", co2[-1])
