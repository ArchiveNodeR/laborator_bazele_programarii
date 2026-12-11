#Ex 1
try:
    ch = input("Enter a character: ")

    oper = ["+", "-", "*", "/", "%", "**", "//"]

    if ch.isdigit():
        print("This is a digit")

    elif ch.isalpha():
        print("This a letter")

    elif ch in oper:
        print("This is an operator")

except ValueError:
    print("404")