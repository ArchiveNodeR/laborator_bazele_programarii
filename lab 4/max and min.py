#Ex 5
try:
    n = int(input("Enter the number of elements: "))

    if n <= 0:
        print("The num must be positive")

    else:
        numbers = []

        for i in range(n):
            num = float(input(f"Enter element {i + 1}: "))
            numbers.append(num)

        print(f"Minimum: {min(numbers)}")
        print(f"Maximum: {max(numbers)}")

except ValueError:
    print("404")