
code_tab = [ ]

with open("input.txt", "r", encoding="utf-8") as f:
    for ligne in f:
        code_tab.append(ligne.strip())

def min_period(s):
    n = len(s)
    for p in range(1, n + 1):
        ok = True
        for i in range(n):
            for j in range(i + p, n, p):
                if s[i] != '?' and s[j] != '?' and s[i] != s[j]:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return p
    return n



total = 0
for ligne in code_tab:
    p = min_period(ligne)
    total += p
    print(f"{ligne!r:30} -> {p}")

print("TOTAL :", total)

code = ""

for ligne in code_tab:
    code += ligne
print(min_period(code))