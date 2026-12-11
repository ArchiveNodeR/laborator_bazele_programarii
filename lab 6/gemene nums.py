# Două numere prime se numesc gemene, dacă diferă cu 2. Să se afișeze toate
# perechile de numere prime gemene de pe segmentul [n, 2n], n>2, utilizând
# procedura.

def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True

def find_twin_primes(n):
    twin_primes = []
    for i in range(n, 2 * n + 1):
        if is_prime(i) and is_prime(i + 2):
            twin_primes.append((i, i + 2))
    return twin_primes

try:
    n = int(input("Enter a number greater than 2: "))
    if n <= 2:
        print("Please enter a number greater than 2.")
    else:
        twin_primes = find_twin_primes(n)
        if twin_primes:
            print(f"Twin prime pairs in the range [{n}, {2*n}]:")
            for pair in twin_primes:
                print(pair)
        else:
            print(f"No twin prime pairs found in the range [{n}, {2*n}].")

except ValueError:
    print("404: Invalid input or NaN")