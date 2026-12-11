def PALINDROM(n):
    original = n
    invers = 0

    while n > 0:
        invers = invers * 10 + n % 10
        n //= 10
    return original == invers

for i in range(100, 301):
    if PALINDROM(i) and PALINDROM(i * i):
        print(i, end=" ")