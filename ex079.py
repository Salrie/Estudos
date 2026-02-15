valores = []

while True:

    num = int(input("Digite um valor:"))

    if num not in valores:
        valores.append(num)
    else:
        print("O valor ja está na lista")

    continuar = str(input("Quer continuar? [S/N]")).upper()
    if continuar == "N":

        break

valores.sort()
print(valores)