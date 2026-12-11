#Ex 4 lab 1
while True:
    try:
        num = int(input("Enter a 4 digit number: "))
        set1 = True #flag check

        if num < 1000 or num > 9999:
            print("Enter only 4 digit number")
            set1 = False

        if num < 0:
            print("Enter only positive number")
            set1 = False

        if set1 != False:
            #change the position of the first and last digit
            first_num = num // 1000 
            last_num = num % 10
            new_num = last_num * 1000 + (num % 1000) // 10 * 10 + first_num
            print("The new number after changing the position of the first and last digit is:", new_num)

            #change the position of the second and third digit
            second_num = num // 100 % 10
            third_num = num // 10 % 10
            new_num2 = first_num * 1000 + third_num * 100 + second_num * 10 + last_num
            print("The new number after changing the position of the second and third digit is:", new_num2)

            #change the second and third digit with zero
            new_num3 = first_num * 1000 + 0 * 100 + 0 * 10 + last_num
            print("The new number after changing the second and third digit with zero is:", new_num3)

    except ValueError:
        print("Invalid input")
        break