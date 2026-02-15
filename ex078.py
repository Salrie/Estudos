conti = menor = maior = maiorp = menorp = 0
valores = []

for cont in range (0,5):
    valores.append(int(input("Digite um valor: ")))






for pos,contador in enumerate(valores):
    conti+=1

    if conti == 1:
        maior = menor = contador
        maiorp = menorp = pos
    else:
        if contador > maior:
            maior = contador
            maiorp = pos
        if contador < menor:
            menor = contador
            menorp = pos


    
    


print(valores)
print(menor,maior)
print(menorp,maiorp)