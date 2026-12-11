try:
    a, b, c = map(float, input("Enter nums for ax2 + bx + c = 0: ").split())

    delta = b**2 - 4*a*c

    if delta >= 0:
        x1 = (-b + delta**0.5) / (2*a)
        x2 = (-b - delta**0.5) / (2*a)
        print(f"The roots are: x1 = {x1:.2f}, x2 = {x2:.2f}")

    else:
        print("NaN: No real roots")

except ValueError:
    print("404: Invalid input or NaN")