#Ex 1
while True:
    try:
        a, b, c = map(float, input("Enter 3 numbers: ").split())

        dif = max(a, b, c) - min(a, b, c)

        print(dif)

    except ValueError:
        print("404")
        break