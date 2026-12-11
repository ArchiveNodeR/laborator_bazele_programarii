# # Să se elaboreze o procedură care determină numărul divizorilor unui număr natural.
# Să se utilizeze procedura la determinarea numărului divizorilor ale numerelor din
# intervalul 10..30

def count_divisors(n):
    if n < 1:
        raise ValueError("Input must be a natural number greater than 0")

    count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            count += 1

    return count

try:

    for num in range(10, 31):
        divisors_count = count_divisors(num)
        print(f"Number: {num}, Divisors: {divisors_count}")
        
except ValueError as e:
    print(f"Error: {e}")