# Se citește un tablou bidimensional A cu n linii și m coloane (m<=30, n<=30) cu
# elemente numere întregi. Scrieți un program care afișează tabloul după ștergerea
# coloanelor care conțin numere negative

n = int(input("Introdu numărul de linii (n): "))
m = int(input("Introdu numărul de coloane (m): "))

A = []
for i in range(n):
    linie = []
    for j in range(m):
        valoare = int(input(f"A[{i}][{j}] = "))
        linie.append(valoare)
    A.append(linie)

coloane_valide = []
for j in range(m):
    are_negativ = False
    for i in range(n):
        if A[i][j] < 0:
            are_negativ = True
            break
    if not are_negativ:
        coloane_valide.append(j)

print("Tabloul obținut:")
if len(coloane_valide) > 0:
    for i in range(n):
        linie_noua = [A[i][j] for j in coloane_valide]
        print(*linie_noua)
else:
    print("Toate coloanele au conținut numere negative, tabloul a rămas gol.")
