# On va créer un programme ou on va récupérer un nombre
# L'objectif du programme c'est de determiner si ce nombre est tres petit, petit, moyen, grand, ou tres grand
# Tres petit : entre 0 et 20
# Petit : Entre 20 et 40
# Moyen : entre 40 et 60
# Grand : Entre 60 et 80
# Tres grand : Entre 80 et 100

nombre = 55

if nombre < 20:
    print("Tres petit")
elif nombre < 40:
    print("Petit")
elif nombre < 60:
    print("Moyen")
elif nombre < 80:
    print("Grand")
elif nombre < 100:
    print("Tres grand")

