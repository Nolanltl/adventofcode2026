def nb_carre(grid):
    longueur = len(grid)
    largeur = len(grid[0])
    total = 0
    for i in range(longueur):
        for j in range(largeur):
            if grid[i][j] == "#":
                for a in range(1, min(longueur - i, largeur - j)):
                    if (grid[i+a][j] == "#" and
                        grid[i][j+a] == "#" and
                        grid[i+a][j+a] == "#"):
                        total += 1
    return total


def nb_carres_rotations(grid):
    H = len(grid)
    W = len(grid[0])
    arbres = [(r, c) for r in range(H) for c in range(W) if grid[r][c] == '#']
    arbres_set = set(arbres)
    total = 0

    for (r, c) in arbres:
        for (r2, c2) in arbres:
            if (r2, c2) == (r, c):
                continue
            dx = r2 - r
            dy = c2 - c
            # rotation de 90° : (dx, dy) -> (-dy, dx)
            r3, c3 = r + (-dy), c + dx
            r4, c4 = r2 + (-dy), c2 + dx
            if (r3, c3) in arbres_set and (r4, c4) in arbres_set:
                total += 1

    return total // 4






grid = []
with open("input.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        ligne = ligne.strip()
        if ligne:                     
            grid.append(list(ligne))

print(nb_carre(grid))
print(nb_carres_rotations(grid))