#Ex 1 lab
while True:
    try:
        years = int(input("Enter how many years: "))

        if years < 0:
            print("Enter a only positive values")
            continue
        
        else:
            months = years * 12
            days = years * 365
            hours = days * 24
            print(f"{months} luni {days} zile {hours} ore")
            continue
        
    except ValueError:
        print("Invalid input")
        break