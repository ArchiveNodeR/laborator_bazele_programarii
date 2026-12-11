def TREUG(a, b, c):
    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        return "Este triunghi"
    else:
        return "Nu este triunghi"


while True:
    num1, num2, num3 = map(float, input("Enter strict three nums separeted by space: ").split())

    if num1 != 0 and num2 != 0 and num3 != 0:
        print(TREUG(num1, num2, num3))
    else:
        break

