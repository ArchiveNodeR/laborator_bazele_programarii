# #Ex 10
# Să se elaboreze un program care verifică dacă un număr natural nenul dat este
# „perfect”, adică este egal cu suma divizorilor săi proprii, inclusiv 1. Exemplu:
# 6=1+2+3 este număr perfect.

try:
    num = int(input("Enter a natural number: "))

    if num <= 0:
        print("The number must be a natural number")

    else:
        divisors_sum = 0

        for i in range(1, num):
            if num % i == 0:
                divisors_sum += i

        if divisors_sum == num:
            print(f"{num} is a perfect number")
        else:
            print(f"{num} is not a perfect number")

except ValueError:
    print("404")