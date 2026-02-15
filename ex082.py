lista = []
pares = []
impares = []
while True:
    n = int(input("Digite um valor: "))
    lista.append(n)
    
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

    continuar = str(input("Quer continuar? [S/N]")).upper()
    if continuar == "N":
        break


print(lista)
print(pares)
print(impares)
      