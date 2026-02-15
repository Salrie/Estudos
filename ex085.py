numeros = [[],[]]
for c in range(1,8):

    valor = (int(input(f"Digite o {c} numero: ")))
    if valor % 2 == 0:
        numeros[0].append(valor)
    else:
        numeros[1].append(valor)


print(numeros[0])
print(numeros[1])