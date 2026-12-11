#Ex 13 lab
import math

try:
    X, Y, Z = map(float, input("X(Kb), Y(Kb), Z(Kb): ").split())

    if X < 0 or Y < 0 or Z < 0:
        print("Enter positive data")

    else:
        total_kb = X + Y + Z 
        disk_capacity_kb = 1.41 * 1024

        if total_kb % disk_capacity_kb == 0:
            nr_dischete = total_kb / disk_capacity_kb
            print(f"Numbers of disket are: {nr_dischete}")

        if total_kb % disk_capacity_kb != 0:

            nr_dischete = math.ceil(total_kb / disk_capacity_kb)
            print(f"Numbers of disket are: {nr_dischete}")

except ValueError:
    print("404")