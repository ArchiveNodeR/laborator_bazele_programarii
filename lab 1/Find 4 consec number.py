#Ex 3 lab 1
while True:
    try:
        num = int(input("Enter a number: "))
        flag = True #flag check

        if num < 0:
            print("Enter a positive number")
            flag = False

        if flag != False:
            #Finding the 4 consec numbers
            num1 = num - 2
            num2 = num - 1
            num4 = num + 1
            num5 = num + 2

            print(f"The 4 consecutive numbers are: {num1}, {num2}, {num}, {num4}, {num5}")

    except ValueError:
        print("404")
        break