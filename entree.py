prenom = input("Quel est votre prenom ?")

print("Bonjour " + prenom)

age = input("Quel age as-tu ?")

print("Vous avez "+age+" ans")

if int(age) >= 18:
    print("Vous etes majeur !")
else:
    print("Vous etes mineur")