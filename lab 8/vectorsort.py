# Să se elaboreze un program care completează un vector A cu n numere naturale citite
# de la tastieră și ordonează crescător prima jumătate și descrescător cea de a doua
# jumătate a vectorului. La final programul afișează pe ecran vectorul obținut.

n = int(input("Introdu numărul de elemente (n): "))

A = []
for i in range(n):
    numar = int(input(f"A[{i}] = "))
    A.append(numar)

mijloc = n // 2

prima_jumatate = sorted(A[:mijloc])
a_doua_jumatate = sorted(A[mijloc:], reverse=True)

A_rezultat = prima_jumatate + a_doua_jumatate
print("Vectorul obținut:", A_rezultat)
