#Ex 7
# When entering 213 it show două sute treizeci și trei instead of două sute treisprezece

num = int(input("Enter a num between 100 and 999: "))

if num < 100 or num > 999:
    print("Enter a num between 100 and 999")

elif num >= 100 and num <= 999:
    hundreds = num // 100
    tens = (num // 10) % 10
    units = num % 10

    hundreds_dict = {1: "o sută", 2: "două sute", 3: "trei sute", 4: "patru sute", 5: "cinci sute",
                     6: "șase sute", 7: "șapte sute", 8: "opt sute", 9: "nouă sute"}

    tens_dict = {1: "zece", 2: "douăzeci", 3: "treizeci", 4: "patruzeci", 5: "cincizeci",
                 6: "șaizeci", 7: "șaptezeci", 8: "optzeci", 9: "nouăzeci"}

    teens_dict = {1: "unsprezece", 2: "doisprezece", 3: "treisprezece", 4: "paisprezece",
                  5: "cincisprezece", 6: "șaisprezece", 7: "șaptesprezece",
                  8: "optsprezece", 9: "nouăsprezece"}
    
    units_dict = {1: "unu", 2: "doi", 3: "trei", 4: "patru", 5: "cinci",
                  6: "șase", 7: "șapte", 8: "opt", 9: "nouă"}
    

    result = hundreds_dict[hundreds]

    if tens == 1:
        if units == 0:
            result += f" {tens_dict[tens]}"
        else:
            result += f" {teens_dict[units]}"
    else:
        if tens > 1:
            result += f" {tens_dict[tens]}"
        if units > 0:
            result += f" {units_dict[units]}"

    print(result)