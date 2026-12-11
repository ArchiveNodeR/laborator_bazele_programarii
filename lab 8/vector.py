# Să se elaboreze un program care completează un vector A cu n numere întregi citite
# de la tastieră și calculează produsul valorilor impare situate pe poziții pare.

n = int(input("Introdu numărul de elemente (n): "))

A = []
for i in range(n):
    numar = int(input(f"A[{i}] = "))
    A.append(numar)

produs = 1
gasit = False  

for i in range(n):
    if i % 2 == 0 and A[i] % 2 != 0:
        produs *= A[i]
        gasit = True

print("Vectorul A:", A)
if gasit:
    print("Produsul valorilor impare de pe poziții pare este:", produs)
else:
    print("Nu există valori impare pe poziții pare.")
