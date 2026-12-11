def count_divisors(n):
    count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            count += 1
    return count

def is_composite(n):
    if n < 4:
        return False
    return count_divisors(n) > 2

try:
    num = int(input("Enter a number: "))

    if is_composite(num):
        print(f"{num} is a composite number.")
    else:
        print(f"{num} is not a composite number.")

except ValueError:
    print("404: Invalid input or NaN")