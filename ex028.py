import random
num = int(input("Digite um numero de 0 a 5: "))
if num == random.randrange(0,6):
    print("Acertou")
else:
    print("Errou")