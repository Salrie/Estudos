tot = pesado = 0
pessoa = list()
dados = list()
maior = menor = 0

while True:

    dados.append(str(input("Qual seu nome: ")))
    dados.append(float(input("Qual seu peso: ")))
    if len(pessoa) == 0:
        maior = menor = dados[1]
    else:
        if dados[1] > maior:
            maior = dados[1]
        if dados [1] < menor:
            menor = dados[1]
    pessoa.append(dados[:])
    dados.clear()

    continuar = str(input("Quer continuar? [S/N]")).upper()
    if continuar == "N":
        break


    