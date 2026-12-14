def nb_carre(grid):
    largeur = len(grid[0])
    longueur = len(grid)
    for i in range(longueur):
        for j in range(largeur):
            if grid[i][j] == "#":
                for a in range(i,len(grid)):