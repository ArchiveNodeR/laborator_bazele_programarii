# Se citește un text de cel mult 255 de caractere. Scrieți un program care determină
# numărul de perechi de câte 2 litere alăturate identice

text = input("Introdu textul: ")[:255]

perechi = 0

for i in range(len(text) - 1):
    if text[i].isalpha() and text[i] == text[i + 1]:
        perechi += 1

print("Numărul de perechi de litere alăturate identice:", perechi)
