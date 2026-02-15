maiorpeso = 0
menorpeso = 0
for c in range(1,6):
    peso = float(input("Digite seu peso: "))
    if c == 1:
        maiorpeso = peso
        menorpeso = peso
    if peso > maiorpeso:
        maiorpeso = peso
    elif peso < menorpeso:
        menorpeso =  peso




print(maiorpeso)
print(menorpeso)
