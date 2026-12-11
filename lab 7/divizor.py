def cmmdc (a, b):
    while b != 0:
        a, b = b, a % b
    return a

num1 = int(input("Enter fir num: : "))
num2 = int(input("Enter sec num: "))
num3 = int(input("Enter third num: "))

result = cmmdc(cmmdc(num1, num2), num3)

print(f"{result}")