#Ex 5 lab 1
while True:
    try:
        num = int(input("Enter a 4 digit number: "))
        flag = True #flag check

        if num < 1000 or num > 9999:
            print("Enter only 4 digit number")
            flag = False

        if num < 0:
            print("Enter only positive number")
            flag = False

        if flag != False:
            #Getting the numbers
            three_digit_num = num % 1000
            two_digit_num = num % 100
            last_digit_num = num % 10

            #Calculating the sum
            sum = three_digit_num + two_digit_num + last_digit_num
            print(f"The sum is: {sum}")

    except ValueError:
        print("404")
        break