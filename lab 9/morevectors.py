# Să se elaboreze un program care completează un vector A cu n numere întregi citite
# de la tastieră și determină dacă toate elementele vectorului sunt numere pare.

n = int(input("Introdu numărul de elemente (n): "))

A = []
for i in range(n):
    numar = int(input(f"A[{i}] = "))
    A.append(numar)

toate_pare = True

for x in A:
    if x % 2 != 0:        
        toate_pare = False
        break             

if toate_pare:
    print("Da, toate elementele vectorului sunt numere pare.")
else:
    print("Nu, vectorul conține și numere impare.")
