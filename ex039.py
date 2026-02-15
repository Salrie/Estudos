ano = int(input("Digite seu ano de nascimento: "))
idade = 2025 - ano
if idade <= 17:
    print("voce ainda vai se alistar")
    print(f"Voce deve se alistar em {18 - idade} anos")

elif idade == 18:
    print("Voce deve se alistar esse ano")
else:
    print("Ja passou do tempo de voce de alistar")
    print(f"Voce deveria ter se alistado a {idade - 18} anos atras")