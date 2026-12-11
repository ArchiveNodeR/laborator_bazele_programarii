# În calculatorul unui hotel se înscrie următoarea informație despre persoanele cazate:
# numele, țara din care a sosit, vârsta și scopul călătoriei. Să se formeze un tabel cu
# informații despre n (n<=100) persoane și:
#  să se calculeze câte persoane au sosit din fiecare țară;
#  informația despre persoane care au sosit din țară X (citită de la tastatură).

n = int(input("Introdu numărul de persoane cazate (n <= 100): "))
persoane = []

for i in range(n):
    print(f"\n--- Persoana {i + 1} ---")
    nume = input("Nume: ")
    tara = input("Țara din care a sosit: ")
    varsta = int(input("Vârsta: "))
    scop = input("Scopul călătoriei: ")
    
    persoane.append({
        "nume": nume,
        "tara": tara,
        "varsta": varsta,
        "scop": scop
    })

contor_tari = {}
for p in persoane:
    t = p["tara"]
    contor_tari[t] = contor_tari.get(t, 0) + 1

print("\n=== NUMĂR DE PERSOANE PE ȚĂRI ===")
for tara, numar in contor_tari.items():
    print(f"{tara}: {numar} persoană/persoane")

tara_cautata = input("\nIntrodu țara X pentru căutare: ")
gasite = [p for p in persoane if p["tara"].lower() == tara_cautata.lower()]

print(f"\n=== PERSOANE SOSITE DIN {tara_cautata.upper()} ===")
if len(gasite) > 0:
    for p in gasite:
        print(f"Nume: {p['nume']}, Vârsta: {p['varsta']} ani, Scop: {p['scop']}")
else:
    print(f"Nu există persoane cazate din {tara_cautata}.")
