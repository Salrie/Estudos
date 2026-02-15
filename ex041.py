ano = int(input("Digite seu ano de nascimento: "))
idade = 2025 - ano
if idade <= 9:
    print("mirim")
elif idade <= 14:
    print("infantil")
elif idade <= 19:
    print("Junior")
elif idade <= 20:
    print("senior")
else:
    print("master")