num1 = float(input("Digite a primeira reta: "))
num2 = float(input("Digite a segunda reta: "))
num3 = float(input("Digite a terceira reta: "))
if num1 + num2 > num3 and num2+num3 >num1 and num1 +num3 > num2:
    print("forma um retangulo")
else:
    print("não forma")