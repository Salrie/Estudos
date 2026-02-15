casa = float(input("Valor da casa: "))
salario = float(input("Seu salario: "))
anos = int(input("Quantos anos vai pagar: "))
minimo = salario * (30 /100)
parcela = casa / (anos * 12)
if minimo >= parcela:
    print("emprestimo concecido")
else:
    print("emprestimo negado")