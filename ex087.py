import random, time
megasena = list()
tot = 0

sorteios = int(input("Quantos jogos você quer que eu sorteie? "))

while sorteios != tot:


    megasena = [random.randrange(1,60),random.randrange(1,60),random.randrange(1,60),random.randrange(1,60),random.randrange(1,60),random.randrange(1,60)]
    megasena.sort()
    print(f"jogo {tot+1}: {megasena}")
    time.sleep(1)
    megasena.clear
    tot+=1