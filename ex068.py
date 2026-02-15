import random

soma = cont = 0

while True:

    valorm = random.randrange(1,10)

    valorj = int(input("Digite um valor: "))
    pi = str(input("Par ou impar: ")).upper()
    soma = valorj + valorm

    if soma % 2 == 0 and pi == "P":
        print(f"Você jogou {valorj} e o computador {valorm}, total de {soma} você VENCEU.")
        cont += 1
    elif soma % 2 == 1 and pi =="I":
        print(f"Você jogou {valorj} e o computador {valorm}, total de {soma} você VENCEU.")
        cont += 1
    else:
        print(f"Você jogou {valorj} e o computador {valorm}, total de {soma} você PERDEU.")
        break

print(f"GAME OVER, você venceu {cont} vezes")


    