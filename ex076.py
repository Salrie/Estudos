listagem = ("Lápis",1.75,"Borracha",2.00,"Caderno",15.90,"Estojo",25.90,"Transferidor",4.20,"Compasso",9.99,"Mochila",120.32,"Canetas",22.30,"Livros",34.90)

for cont in range(0,len(listagem)):
    if cont % 2 == 0:
        print(f"{listagem[cont]:.<30}", end=" " "R$")
    else:
        print(listagem[cont])