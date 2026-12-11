#Ex 9 lab 1
while True:
    try:
        area = float(input("Enter the area of the square: "))

        if area < 0:
            print("Area cannot be negative. Please enter a positive value.")
            continue

        else:
            side_length = area ** 0.5
            print(f"The length of each side of the square is: {side_length:.2f}")

            perimeter = 4 * side_length
            print(f"The perimeter of the square is: {perimeter:.2f}")
            continue 

    except ValueError:
        print("Invalid input")
        break