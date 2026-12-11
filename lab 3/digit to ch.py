#Ex 5
try:
    cifre_in_cuvinte = ["zero", "unu", "doi", "trei", "patru","cinci", "șase", "șapte", "opt", "nouă"]

    n = int(input("Introduceți o cifră (0-9): "))

    if 0 <= n <= 9:
        print(cifre_in_cuvinte[n])
    else:
        print("Numărul introdus nu este o cifră (0-9)")

except ValueError:
    print("404")