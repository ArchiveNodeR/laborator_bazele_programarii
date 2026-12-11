# Se citește un șir de caractere format din cel mult 20 de litere mici din alfabetul englez
# și un număr natural k<=20. Scrieți un program care afișează de k ori cel de al k-lea
# caracter din șirul respectiv. Exemplu: ‘algoritm’ și k=5
# ‘rrrrr’

sir = input("Introdu șirul de caractere: ")[:20]
k = int(input("Introdu numărul natural k: "))

if 1 <= k <= len(sir):
    caracter = sir[k - 1]
    rezultat = caracter * k
    print("Rezultat:", rezultat)
else:
    print("Eroare: k depășește lungimea șirului introdus.")
