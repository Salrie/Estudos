cont = 0
soma = 0
parar = 0



while parar != 999:
    parar = int(input("Digite um numero [999 para parar]: "))
    if parar != 999:
        cont += 1
        soma = soma + parar


print(cont)
print(soma)