homem  = menorM = maior = 0

while True:
    idade = int(input("Qual sua idade? "))
    c = " "
    sexo = " "
    while sexo not in "MF":
        sexo = str(input("Qual seu sexo? [M/F]")).upper().strip()[0]



    if idade > 18:
        maior += 1
    if sexo == "M":
        homem += 1
    if sexo == "F" and idade > 20:
        menorM += 1

    while c not in "SN":
        c = str(input("Quer continuar? [S/N]")).upper().strip()[0]
    if c == "N":
        print(maior,homem,menorM)
        break
        


