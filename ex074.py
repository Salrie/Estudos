import random
conti = menor = maior = 0

num = (random.randrange(1,11),random.randrange(1,11),random.randrange(1,11),random.randrange(1,11),random.randrange(1,11),)

for contador in num:
    conti+=1

    if conti == 1:
        maior = menor = contador
    else:
        if contador > maior:
            maior = contador
        if contador < menor:
            menor = contador


print(num)
print(menor,maior)