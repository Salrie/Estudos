nota1 = float(input("Digite sua nota: "))
nota2 = float(input("Digite outra nota: "))
media = (nota1 +nota2) / 2
if 5.0 > media:
    print("Você foi reprovado")
elif 5.0 <= media and 6.9 > media:
    print("Recuperação")
else:
    print("Aprovado")