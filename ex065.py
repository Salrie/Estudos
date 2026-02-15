continuar = " "
soma = cont = media = maior = menor = 0



while continuar != "N":
    num = int(input("Digite um numero: "))
    cont += 1


    if cont == 1:
        maior = menor = num
    else:
        if num > maior:
            maior = num
        if num < menor:
            menor = num


    soma = num + soma
    media = soma / cont


    continuar = str(input("Quer continuar? ")).upper()


print(menor,maior,media)