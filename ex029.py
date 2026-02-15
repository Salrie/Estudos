velo = int(input("Qual sua velocidade? "))
if velo > 80:
    multa = (velo-80) * 7
    print(f"Você foi multado em R${multa}")
else:
    print("Nao")