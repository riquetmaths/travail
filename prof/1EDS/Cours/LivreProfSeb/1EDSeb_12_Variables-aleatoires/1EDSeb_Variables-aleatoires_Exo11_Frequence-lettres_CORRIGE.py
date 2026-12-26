# 1EDSeb - Variables aléatoires, exercice 11 : fréquence d'une lettre dans un texte
# texte : lettres minuscules, sans accent, sans espace ni ponctuation


def frequence(texte, lettre):
    n = 0
    for c in texte:
        if c == lettre:
            n = n + 1
    return n / len(texte)


print(frequence("probabilite", "b"))

# Comparaison de deux langues (même article de la Déclaration des droits de l'homme)
francais = "touslesetreshumainsnaissentlibresetegauxendigniteetendroits"
anglais = "allhumanbeingsarebornfreeandequalindignityandrights"
for lettre in "ehs":
    print(lettre, round(frequence(francais, lettre), 3), round(frequence(anglais, lettre), 3))
