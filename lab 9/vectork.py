# Să se elaboreze un program care citește de la tastieră un număr întreg k, completează
# un vector A cu n numere întregi citite de la tastieră și determină poziția primului
# element din tabloul mai mare decât k

k = int(input("Introdu numărul întreg k: "))
n = int(input("Introdu numărul de elemente (n): "))

A = []
for i in range(n):
    numar = int(input(f"A[{i}] = "))
    A.append(numar)

pozitie = -1

for i in range(n):
    if A[i] > k:
        pozitie = i
        break

if pozitie != -1:
    print(f"Primul element mai mare decât {k} este {A[pozitie]}, pe poziția {pozitie}.")
else:
    print(f"Nu există niciun element mai mare decât {k} în vector.")
