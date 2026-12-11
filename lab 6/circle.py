#Să se elaboreze o procedură care calculează aria și perimetrul circumferinței de 
#razar care este introdusă de la tastieră.

def cal_circle(radius):
    import math
    area = math.pi * radius ** 2
    perimeter = 2 * math.pi * radius
    return area, perimeter

try: 

    radius = float(input("Enter the circle radius:"))

    if radius < 0:
        raise ValueError("Radius cannot be negative")

    else:
        area, perimeter = cal_circle(radius)
        print(f"Area: {area:.2f}, Perimeter: {perimeter:.2f}")

except ValueError:
    print("404: Invalid input or NaN")