# Se cunosc rezultatele obținute la examenul de admitere la liceu: nume, prenume și
# notele obținute de către fiecare elev la cele doua probe de examen. Să se formeze un
# tabel cu informații despre n (n<=100) elevi și să se afișeze:
#  lista candidaților admiși la acest examen în ordine descrescătoare a mediilor
# obținute, știind că numărul de locuri este 50, iar media minimă la admitere este
# 5.00;
#  lista elevilor respinși în ordine alfabetică

n = int(input("Introdu numărul de elevi (n <= 100): "))
elevi = []

for i in range(n):
    print(f"\n--- Elevul {i + 1} ---")
    nume = input("Nume: ")
    prenume = input("Prenume: ")
    nota1 = float(input("Nota proba 1: "))
    nota2 = float(input("Nota proba 2: "))
    media = (nota1 + nota2) / 2
    
    elevi.append({
        "nume": nume,
        "prenume": prenume,
        "nota1": nota1,
        "nota2": nota2,
        "media": media
    })

eligibili = [e for e in elevi if e["media"] >= 5.00]
eligibili_sortati = sorted(eligibili, key=lambda x: x["media"], reverse=True)

admisi = eligibili_sortati[:50]
respinsi = eligibili_sortati[50:] + [e for e in elevi if e["media"] < 5.00]

respinsi_sortati = sorted(respinsi, key=lambda x: (x["nume"].lower(), x["prenume"].lower()))

print("\n=== LISTA CANDIDAȚILOR ADMIȘI ===")
for e in admisi:
    print(f"{e['nume']} {e['prenume']} - Media: {e['media']:.2f}")

print("\n=== LISTA ELEVILOR RESPINȘI ===")
for e in respinsi_sortati:
    print(f"{e['nume']} {e['prenume']} - Media: {e['media']:.2f}")