import random
escolhaj = str(input("Pedra, papel ou tesoura: "))
escolhac = random.choice(["pedra","papel","tesoura"])

if escolhaj == "pedra" and escolhac == "tesoura":
    print(f"o jogador escolheu {escolhaj} e o computador {escolhac}")
    print("Jogador venceu")
elif escolhaj == "tesoura" and escolhac == "papel":
    print(f"o jogador escolheu {escolhaj} e o computador {escolhac}")
    print("Jogador venceu")
elif escolhaj == "papel" and escolhac == "pedra":
    print(f"o jogador escolheu {escolhaj} e o computador {escolhac}")
    print("Jogador venceu")
elif escolhaj == "tesoura" and escolhac == "pedra":
    print(f"o jogador escolheu {escolhaj} e o computador {escolhac}")
    print("Computador venceu")
elif escolhaj == "papel" and escolhac == "tesoura":
    print(f"o jogador escolheu {escolhaj} e o computador {escolhac}")
    print("Computador venceu")
elif escolhaj == "pedra" and escolhac == "papel":
    print(f"o jogador escolheu {escolhaj} e o computador {escolhac}")
    print("Computador venceu")
else:
    print("empatou")