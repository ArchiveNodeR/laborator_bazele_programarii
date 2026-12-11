# function NUMAR

def NUMAR(n):

    if n < 2:
        return False

    for d in range(2, int(n**0.5)+1):
        if n % d == 0:
            return False
    return True


a = int(input("Fir num: "))
b = int(input("Sec num: "))

if 1 <= a < b <= 9999:
    gasit = False
    for i in range(a, b + 1):
        if NUMAR(i):
            gasit = True
            break
    print("DA" if gasit else "NU")
else:
    print("Date invalide")
