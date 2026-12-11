import pickle

tari = []

with open("in.txt", "r", encoding="utf-8") as f:
    while True:
        nume = f.readline().strip()

        if not nume:
            break

        capitala = f.readline().strip()
        continentul = f.readline().strip()
        suprafata = float(f.readline().strip())
        locuitori = int(f.readline().strip())

        tara = {
            "nume": nume,
            "capitala": capitala,
            "continentul": continentul,
            "suprafata": suprafata,
            "locuitori": locuitori
        }

        tari.append(tara)


with open("Tara.dat", "wb") as f:
    pickle.dump(tari, f)


with open("Tara.dat", "rb") as f:
    tari = pickle.load(f)


with open("out.txt", "w", encoding="utf-8") as f:

    capitala_cautata = input("Introduceti capitala: ")

    f.write("1. Tara si continentul pentru capitala data:\n")

    gasit = False

    for tara in tari:
        if tara["capitala"].lower() == capitala_cautata.lower():
            f.write("Tara: " + tara["nume"] + "\n")
            f.write("Continentul: " + tara["continentul"] + "\n")
            gasit = True

    if not gasit:
        f.write("Capitala nu a fost gasita!\n")


    f.write("\n2. Tarile cu cea mai mare suprafata:\n")

    suprafata_maxima = max(tara["suprafata"] for tara in tari)

    for tara in tari:
        if tara["suprafata"] == suprafata_maxima:
            f.write(
                tara["nume"] + " - " +
                str(tara["suprafata"]) + " km2\n"
            )


    f.write("\n3. Tarile ordonate descrescator dupa numarul de locuitori:\n")

    tari.sort(key=lambda tara: tara["locuitori"], reverse=True)

    for tara in tari:
        f.write(
            tara["nume"] + " - " +
            str(tara["locuitori"]) + " locuitori\n"
        )

print("Programul a fost executat cu succes!")
print("Rezultatele se gasesc in fisierul out.txt.")
