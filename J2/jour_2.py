from collections import Counter

with open("input.txt", "r", encoding="utf-8") as f:
    programme = f.read().strip()

dico_id_couleur = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
sequence = "roygbv"

# --- Partie 1 : table des distances (votre code) ---
tab_valeur_deplacement = [[0 for i in range(6)] for i in range(6)]
for depart in range(6):
    for destination in range(6):
        if depart == destination:
            tab_valeur_deplacement[depart][destination] = 6
        elif destination < depart:
            tab_valeur_deplacement[depart][destination] = 6 + destination - depart
        else:
            tab_valeur_deplacement[depart][destination] = destination - depart

# --- Partie 2 : réarrangement du programme ---
# Compter combien de fois chaque couleur apparaît
restant = Counter(dico_id_couleur[c] for c in programme)

# Construire le programme réarrangé
programme_rearrange = []
actuel = 0  # le robot démarre à un waypoint rouge

for _ in range(len(programme)):
    # Parmi les couleurs encore disponibles, choisir celle qui donne
    # la plus grande distance depuis la position actuelle
    meilleur = None
    meilleure_distance = -1
    for couleur in range(6):
        if restant[couleur] > 0:
            d = tab_valeur_deplacement[actuel][couleur]
            if d > meilleure_distance:
                meilleure_distance = d
                meilleur = couleur
    programme_rearrange.append(sequence[meilleur])
    restant[meilleur] -= 1
    actuel = meilleur

print("Programme réarrangé :", "".join(programme_rearrange))

# --- Calcul de la distance du programme réarrangé ---
distance = 0
actuel = 0
for c in programme_rearrange:
    suivant = dico_id_couleur[c]
    distance += tab_valeur_deplacement[actuel][suivant]
    actuel = suivant

print(distance)