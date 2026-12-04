with open("input.txt", "r", encoding="utf-8") as f:
    input = f.read().strip()

sequence = "roygbv"


dico_id_couleur = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

tab_valeur_deplacement = [[0 for i in range(6)] for i in range(6)]

for depart in range(6):
    for destination in range(6):
        if depart == destination:
            tab_valeur_deplacement[depart][destination] = 6
        elif destination < depart:
            tab_valeur_deplacement[depart][destination] = 6 + destination - depart
        else:
            tab_valeur_deplacement[depart][destination] = destination - depart



distance = 0
actuel = 0  
for c in input:
    suivant = dico_id_couleur[c]
    distance += tab_valeur_deplacement[actuel][suivant]
    actuel = suivant

print(distance)
