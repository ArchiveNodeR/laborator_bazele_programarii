# Se citește un text de cel mult 255 caractere, care se termină cu caracterul ‘.’ și un șir
# de caractere sc. Scrieți un program care elimină toate aparițiile șirului sc din text.
# Exemplu: ‘abcab dab.’ și sc=‘ab’
#  ‘c d’

text_brut = input("Introdu textul (terminat cu '.'): ")
sc = input("Introdu șirul de eliminat (sc): ")

if '.' in text_brut:
    text = text_brut[:text_brut.index('.')]
else:
    text = text_brut[:255]

rezultat = text.replace(sc, "")

print("Rezultat:", rezultat)
