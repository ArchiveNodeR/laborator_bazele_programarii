while True:
    try:
        old_car, bank, new_car = map(float, input("Enter the old car cost, in bank and new car cost: ").split())

        flag_check = new_car - (old_car + bank)

        if flag_check < new_car:
            temp = new_car - (old_car + bank)
            print(f"Family needs also: {temp:.2f}")
            break

        if old_car < 0 or bank < 0 or new_car < 0:\
            print("Enter positive number")

        if flag_check > new_car or flag_check == 0:
            print(f"Family will have after: {flag_check:.2f}")
            break

    except ValueError:
        print("404")