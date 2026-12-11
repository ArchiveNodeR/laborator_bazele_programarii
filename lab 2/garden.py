#Ex 13
try:
    bags = int(input("Enter the num of bags of seed: "))
    size = 20 #gramm

    lines = int(input("Enter the num of lines: "))
    lenght = int(input("Enter the length of one line in meters: "))
    for_line = int(input("Enter the num of gramm for one meter: "))

    sufficient = (lines * lenght * for_line) / size

    if bags < 0 or lines < 0 or lenght < 0 or for_line < 0:
        print("Numbers can't be negative")

    elif bags >= sufficient:
        print("You have enough seed for your garden.")

    else:
        print("You don't have enough seed for your garden.")

except ValueError:
    print("404")