lista = []
cont = 0


while True:
    n = int(input("Digite um valor: "))
    cont += 1
    lista.append(n)
    
    continuar = str(input("Quer continuar? [S/N]")).upper()
    if continuar == "N":
        break

lista.sort(reverse=True)

if 5 in lista:
    cinco = "O valor 5 faz parte da lista"
else:
    cinco = "O valor 5 não faz parte da lista"

print(f"Você digitou {cont} valores")
print(f"Os valores em ordem decrescente são {lista}")
print(cinco)