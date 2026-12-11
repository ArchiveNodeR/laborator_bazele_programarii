#Ex 2 lab 1
while True:
    try:
        num = int(input("Enter a 4 digit number: "))

        if num < 1000 or num > 9999:
            print("Please enter a 4 digit number only")
            continue

        if num < 0:
            print("Enter only positive values")
            continue

        else:
            new_num = ((num // 1000) * 10) + (num % 10)
            print(f"New number is: {new_num}")
            continue

    except ValueError:
        print("Invalid input")
        break