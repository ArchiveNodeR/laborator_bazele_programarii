# Un magazin alimentar conține produse ce definesc o structură cu următoarele
# câmpuri: denumire, preț și cod numeric. Să se formeze un tabel cu informații despre
# n (n<=100) produse și:
#  să se majoreze prețurile cu 5% în cazul în care codul produselor este mai mic
# sau egal cu 200 și cu 13% dacă este mai mare decât 200.
#  să se afișeze noile prețuri și denumirile produselor;
#  să se afișeze produse cu prețul cel mai mare.

n = int(input("Introdu numărul de produse (n <= 100): "))
produse = []

for i in range(n):
    print(f"\n--- Produsul {i + 1} ---")
    denumire = input("Denumire: ")
    pret = float(input("Preț: "))
    cod = int(input("Cod numeric: "))
    
    produse.append({
        "denumire": denumire,
        "pret": pret,
        "cod": cod
    })

for p in produse:
    if p["cod"] <= 200:
        p["pret"] *= 1.05  
    else:
        p["pret"] *= 1.13  

print("\n=== PRODUSE DUPĂ ACTUALIZAREA PREȚURILOR ===")
for p in produse:
    print(f"{p['denumire']} - Preț nou: {p['pret']:.2f} lei (Cod: {p['cod']})")

if len(produse) > 0:
    pret_maxim = max(p["pret"] for p in produse)
    print(f"\n=== PRODUSE CU PREȚUL CEL MAI MARE ({pret_maxim:.2f} lei) ===")
    for p in produse:
        if p["pret"] == pret_maxim:
            print(f"- {p['denumire']} (Cod: {p['cod']})")