#Ex 8
num = float(input("Enter a real number: "))

if num < -3:
    result = (num ** 2) + 1
    print(f"Result is: {result:.2f}")

elif 3 <= num <= 3:
    result2 = num - 2
    print(f"Result is: {result2:.2f}")

elif num > 3:
    result = (2 * (num ** 2)) - (5 * num) + 1
    print(f"Result is: {result:.2f}")

else:
    print("404")