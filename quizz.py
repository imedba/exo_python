note = 0
print("De quelle couleur est la table ?")

print("a - blanc")
print("b - noir")
print("c - rouge")
print("d - vert")

reponse1 = input("Quelle est votre reponse ? ")
# Ci dessous je pose une condition : Si l'entrée utilisateur (reponse1) est egal à la string "a", alors on rentre dans la condition
if reponse1 == "a":
    print("Bonne réponse !")
    note = note + 1
else:
    print("Mauvaise réponse !")

print("De quelle couleur est l'ordinateur' ?")

print("a - blanc")
print("b - noir")
print("c - rouge")
print("d - vert")

reponse2 = input("Quelle est votre reponse ? ")
# Ci dessous je pose une condition : Si l'entrée utilisateur (reponse1) est egal à la string "a", alors on rentre dans la condition
if reponse2 == "b":
    print("Bonne réponse !")
    note = note + 1
else:
    print("Mauvaise réponse !")

print("De quelle couleur est la boite a lunettes ?")

print("a - blanc")
print("b - noir")
print("c - rouge")
print("d - vert")

reponse3 = input("Quelle est votre reponse ? ")
# Ci dessous je pose une condition : Si l'entrée utilisateur (reponse1) est egal à la string "a", alors on rentre dans la condition
if reponse3 == "d":
    print("Bonne réponse !")
    note = note + 1
else:
    print("Mauvaise réponse !")

print("Vous avez eu "+ str(note)+ "/3")
