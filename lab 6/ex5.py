import math


def area (r):
    return math.pi * r**2

def perf (r):
    return 2 * math.pi * r

raza = int(input("Enter the r: "))

print(f"Area is: {area(raza):.2f} \n Circumferince is: {perf(raza):.2f}")