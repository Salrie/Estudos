media = 0
maioridade = 0
nomemaior = ""
totmenor = 0

for pessoa in range(1,5):
    nome = str(input("Digite seu nome: "))
    idade = int(input("Digite sua idade: "))
    sexo = str(input("Digite seu sexo: "))
    
    media = media + idade
    if sexo == "M" and idade > maioridade:
        maioridade = idade
        nomemaior = nome
    elif sexo == "F" and idade < 20:
        totmenor += 1

media = media / 4
print(f"media de idade: {media}")
print(f"Homem com maior idade: {nomemaior} e ele tem {maioridade} anos")
print(f"Existe {totmenor} mulheres com menos de 20 anos")



