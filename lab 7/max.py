a = float(input("Enter fir num: "))
b = float(input("Enter sec num: "))
c = float(input("Enter third num: "))

result = max(a-b, a, a+b) + max(a, b+c, a-c)

print(result)