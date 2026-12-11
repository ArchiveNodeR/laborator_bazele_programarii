# #Ex 8

try:
    n = int(input("Enter a positive n: "))

    if n <= 0:
        print("Enter a pos number")

    else:
        S = 0
        product = 1

        for i in range(1, n + 1):
            product *= i
            S += product

        print(f"S = {S}")

except ValueError:
    print("404")