# Să se elaboreze un program care afișează numărul de cifre a unui număr.

num = int(input("Enter a num: "))

if num == 0:
    digit_count = 1
else:
    digit_count = 0
    temp = abs(num)
    while temp > 0:
        temp //= 10  
        digit_count += 1

print(digit_count)
