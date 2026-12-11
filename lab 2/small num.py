#Ex 5
x = int(input("Enter a 3 digit num: "))

first_num = x // 100
second_num = x // 10 % 10
last_num = x % 10

big = max(first_num, second_num, last_num)
small = min(first_num, second_num, last_num)
mid = (first_num + second_num + last_num) - big - small

result = small * 100 + mid * 10 + big

print(result)