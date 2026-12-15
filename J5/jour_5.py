def op_1(nombre):
    return str(int(nombre) // 3)

def op_2(nombre):
    return str(int(nombre) * 9)

def op_3(nombre):
    if nombre == "0":
        return "9"
    return nombre + "9"

def op_4(nombre):
    return str(int(nombre) * 7)

def op_5(nombre):
    if len(nombre) <= 1:
        return "0"
    return nombre[:-1]

def op_6(nombre):
    return str(int(oct(int(nombre))[2:]))

def op_7(nombre):
    return nombre.replace("0", "3")

def op_8(nombre):
    return nombre.replace("1", "9")

def op_9(nombre):
    if nombre == "0":
        return "7"
    return nombre + "7"

fonction = [op_1, op_2, op_3, op_4, op_5, op_6, op_7, op_8, op_9]

def nombre_op():
    vus = {"0"}         
    frontiere = {"0"}

    for _ in range(3):   
        nouvelle = set()
        for val in frontiere:
            for f in fonction:
                nv = f(val)
                vus.add(nv)
                nouvelle.add(nv)
        frontiere = nouvelle

    return vus



def nombre_op_2():
    vus = {"0"}         
    frontiere = {"0"}
        
    for _ in range(3):   
        nouvelle = set()
        for val in frontiere:
            for f in fonction:
                nv = f(val)
                vus.add(nv)
                nouvelle.add(nv)
        frontiere = nouvelle

    return vus
resultats = nombre_op()
print("Nombre de valeurs distinctes :", len(resultats))
print("Somme :", sum(int(v) for v in resultats))