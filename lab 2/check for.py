#Ex 8
try: 
    X = int(input("Introduceți un număr natural din exact 3 cifre (100-999): "))


    if 100 <= X <= 999:

        Y = int(input("Introduceți numărul Y: "))


        a = X // 100        
        b = (X // 10) % 10 
        c = X % 10          


        suma = a + b + c
        produs = a * b * c

        print("\n--- REZULTATE ---")


        if 10 <= suma <= 99:
            print(f"1. Suma cifrelor ({suma}) ARE exact 2 cifre: DA")
        else:
            print(f"1. Suma cifrelor ({suma}) ARE exact 2 cifre: NU")


        if 100 <= produs <= 999:
            print(f"2. Produsul cifrelor ({produs}) ARE exact 3 cifre: DA")
        else:
            print(f"2. Produsul cifrelor ({produs}) ARE exact 3 cifre: NU")


        if produs > X:
            print(f"3. Produsul cifrelor ({produs}) este mai mare decât X ({X}): DA")
        else:
            print(f"3. Produsul cifrelor ({produs}) este mai mare decât X ({X}): NU")


        if Y != 0 and suma % Y == 0:
            print(f"4. Suma cifrelor ({suma}) este divizibilă cu Y ({Y}): DA")
        elif Y == 0:
            print("4. Împărțirea la 0 nu este posibilă!")
        else:
            print(f"4. Suma cifrelor ({suma}) este divizibilă cu Y ({Y}): NU")

    else:
        print("Eroare: Numărul introdus nu are exact 3 cifre!")

except ValueError:
    print("404")