# Scrieți un program care citește de la tastatură un număr natural n (2<n<20),
# construiește în memorie și afișează pe ecran o matrice cu n linii și n coloane, care
# memorează pe prima linie valorile de la 1 la n, apoi pe următoarele linii permutările
# circulare la stânga a șirului 1,2,3 . . .n. Exemplu: pentru n=5 se va afișa matricea:
# 1 2 3 4 5
# 2 3 4 5 1
# 3 4 5 1 2
# 4 5 1 2 3
# 5 1 2 3 4

n = int(input("Introdu un număr natural n (2 < n < 20): "))

prima_linie = list(range(1, n + 1))

matrice = []
for i in range(n):
    linie_curenta = prima_linie[i:] + prima_linie[:i]
    matrice.append(linie_curenta)

for linie in matrice:
    print(*linie)
