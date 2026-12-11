# Să se elaboreze un program care completează un vector A cu n numere întregi citite
# de la tastieră și ordonează descrescător elementele vectorului până la poziția k (citită
# de la tastieră) și crescător restul vectorului. La final programul afișează pe ecran
# vectorul obținut

n = int(input("Introdu numărul de elemente (n): "))
A = []
for i in range(n):
    numar = int(input(f"A[{i}] = "))
    A.append(numar)

k = int(input("Introdu poziția k: "))

prima_parte = sorted(A[:k], reverse=True)
a_doua_parte = sorted(A[k:])

A = prima_parte + a_doua_parte

print("Vectorul obținut:", A)