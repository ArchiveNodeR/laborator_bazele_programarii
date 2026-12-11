# Se introduc numere întregi până la introducerea lui 0. Să se elaboreze un program
# care determină de câte ori se schimbă semnul.

schimbari_semn = 0
ultimul_semn = None 
while True:
    numar = int(input("Introduceți un număr întreg (0 pentru oprire): "))
    
    if numar == 0:
        break
        
    semn_curent = numar > 0
    
    if ultimul_semn is not None and semn_curent != ultimul_semn:
        schimbari_semn += 1
        
    ultimul_semn = semn_curent

print(f"Semnul s-a schimbat de {schimbari_semn} ori.")
