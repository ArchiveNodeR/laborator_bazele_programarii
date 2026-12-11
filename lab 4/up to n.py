#Ex 1
try:
    n = int(input("Enter a positive n: "))

    if n < 0:
        print("n is not positive")

    else:
        sum = 0

        for i in range(2, n + 1, 2):
            sum += i

        print(f"The sum is: {sum}")

except ValueError:
    print("404")