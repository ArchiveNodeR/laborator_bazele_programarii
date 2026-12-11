#Ex 14 lab
try:
    num = int(input("Enter a 4 digit number: "))

    if num < 1000 or num > 9999:
        print("Enter only a 4 digit number")

    else:
        total = (num // 10) + (num // 100) + (num // 1000)
        print(f"The sum is: {total}")

except ValueError:
    print("404")