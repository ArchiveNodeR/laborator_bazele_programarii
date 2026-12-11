#Ex 7
try:
    n1, n2, n3, n4, n5, n6, n7, n8, n9, n10 = [int(input(f"Enter num {i+1}: ")) for i in range(10)]

    num_pos = 0
    sum_pos = 0
    num_neg = 0
    sum_neg = 0

    for num in [n1, n2, n3, n4, n5, n6, n7, n8, n9, n10]:
        if num > 0:
            num_pos += 1
            sum_pos += num
        elif num < 0:
            num_neg += 1
            sum_neg += num

    if num_neg > 0:
        avg_neg = sum_neg / num_neg * (-1)

    else:
        avg_neg = 0

    print(f"Number of positive numbers: {num_pos}, Sum of positive numbers: {sum_pos}")
    print(f"Number of negative numbers: {num_neg}, Average of negative numbers: {avg_neg}")

except ValueError:
    print("404")