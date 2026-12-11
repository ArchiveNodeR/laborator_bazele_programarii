# #Ex 9
try:
    raza = float(input("Introduceți raza cercului: "))

    if raza < 0:
        print("Raza nu este un num negativ")

    else:
        diametru = 2 * raza
        lungimea = 2 * 3.14 * raza
        aria = 3.14 * raza ** 2

        print(f"Diametrul cercului este: {diametru}")
        print(f"Lungimea cercului este: {lungimea}")
        print(f"Aria cercului este: {aria}")

except ValueError:
    print("404")