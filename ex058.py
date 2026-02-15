import random
tentativa= 1
numerocerto = random.randrange(11)

print(numerocerto)

resposta = int(input("Adivinhe um numero de 0 a 10: "))


while resposta != numerocerto:
    resposta = int(input("Está errado, tente novamente: "))
    tentativa += 1

print(f"Você acertou em {tentativa} tentativas")