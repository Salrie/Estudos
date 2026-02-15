cont = soma = barato = 0
nomeb = " "
conti= 0
while True:
    prod = str(input("Nome do produto: "))
    preco = float(input("Preço: R$"))

    prodb = " "
    c = " "
    conti += 1

    soma = preco + soma

    if conti  == 1:
        barato = preco
    else:
        if preco < barato:
            barato = preco
            nomeb = prod

    if preco > 1000:
        cont +=1

    print(conti)

    while c not in "SN":
        c = str(input("Quer continuar? [S/N]")).upper().strip()[0]

    if c == "N":
         break

print(f"O total da compra foi : R${soma}")
print(f"Temos {cont} produtos custando mais de R$1000.00")
print(f"O produto mais barato foi {nomeb} custando {barato}")

