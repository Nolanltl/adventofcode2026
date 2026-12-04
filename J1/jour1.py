dico = {}


with open("input.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        if ligne in dico :  
            dico[ligne] += 1
        else:
            dico[ligne] = 1 


def max_3_dico(dico):
    max_1 = 0 
    max_2 = 0
    max_3 = 0 
    id_3 = 0
    id_2 = 0 
    id_1 = 0 
    for key in dico:
        if dico[key] > max_1:
            if dico[key] > max_2:
                if dico[key] > max_3:
                    tempid_3 = max_3
                    tempid_2 = max_2
                    max_3 = dico[key]
                    max_2 = tempid_3
                    max_1 = tempid_2

                    temp_3 = id_3
                    temp_2 = id_2
                    id_3 = key
                    id_2 = temp_3
                    id_1 = temp_2 
                else: 
                    temp = max_2
                    max_2 = dico[key]
                    max_1 = temp

                    temp = id_2
                    id_2 = key
                    id_1 = temp 
            else:
                max_1 = dico[key]
                id_1 = key
    return max_1, max_2, max_3, id_1, id_2, id_3


def min_3_dico(dico):
    min_1 = -1
    min_2 = -1
    min_3 = -1
    id_3 = 0
    id_2 = 0
    id_1 = 0
    for key in dico:
        if dico[key] < min_1 or min_1 == -1:
            if dico[key] < min_2 or min_1 == -1:
                if dico[key] < min_3 or min_1 == -1:
                    tempid_3 = min_3
                    tempid_2 = min_2
                    min_3 = dico[key]
                    min_2 = tempid_3
                    min_1 = tempid_2

                    temp_3 = id_3
                    temp_2 = id_2
                    id_3 = key
                    id_2 = temp_3
                    id_1 = temp_2
                else:
                    temp = min_2
                    min_2 = dico[key]
                    min_1 = temp

                    temp = id_2
                    id_2 = key
                    id_1 = temp
            else:
                min_1 = dico[key]
                id_1 = key
    return min_1, min_2, min_3, id_1, id_2, id_3


print(max_3_dico(dico))
print(793*892*975)

print(min_3_dico(dico))
print(276*741*768)
