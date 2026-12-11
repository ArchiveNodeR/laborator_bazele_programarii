#Ex 2
try:
    day = int(input("Enter a day: "))

    if 1 <= day <= 10:
        print("Decade I")
    elif 11 <= day <= 20:
        print("Decade II")
    elif 21 <= day <= 30:
        print("Decade III")
    elif day == 31:
        print("Decade IV")
    else:
        print("Invalid day")

except ValueError:
    print("404")