# 1STI2D - Statistiques à deux variables - Exercice 11
# Tableau croisé : décennie et hausse annuelle du CO2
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

def compte(d, m, M):
    c = 0
    for i in range(1, len(annees)):
        h = round(co2[i] - co2[i-1], 2)
        if d <= annees[i] < d + 10 and m <= h < M:
            c = c + 1
    return c

annees, co2 = lire(ICI / "1STI_Statistiques-deux-variables_Exos10-11_CO2.csv")
print("décennie   h < 1   1 <= h < 2   h >= 2")
for d in range(1960, 2020, 10):
    print(d, compte(d, 0, 1), compte(d, 1, 2), compte(d, 2, 100), sep="       ")
