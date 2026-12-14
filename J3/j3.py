def nb_carre(grid):
    longueur = len(grid)
    largeur = len(grid[0])
    total = 0
    for i in range(longueur):
        for j in range(largeur):
            if grid[i][j] == "#":
                for a in range(-, min(longueur - i, largeur - j)):
                    if (grid[i+a][j] == "#" and
                        grid[i][j+a] == "#" and
                        grid[i+a][j+a] == "#"):
                        total += 1
    return total


grid = []
with open("input.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        ligne = ligne.strip()
        if ligne:                     
            grid.append(list(ligne))

print(nb_carre(grid))