# Se citește un tablou bidimensional A cu n linii și m coloane (m<=30, n<=30) cu
# elemente numere întregi. Scrieți un program care afișează tabloul obținut prin
# ștergerea liniilor care conțin zerouri.

n = int(input("Introdu numărul de linii (n): "))
m = int(input("Introdu numărul de coloane (m): "))

A = []
for i in range(n):
    linie = []
    for j in range(m):
        valoare = int(input(f"A[{i}][{j}] = "))
        linie.append(valoare)
    A.append(linie)

A_nou = []
for linie in A:
    if 0 not in linie:
        A_nou.append(linie)

print("Tabloul obținut:")
if len(A_nou) > 0:
    for linie in A_nou:
        print(*linie)
else:
    print("Toate liniile au conținut zerouri, tabloul a rămas gol.")
