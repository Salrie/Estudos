import random
alun1 = str(input("Nome do primeiro aluno: "))
alun2 = str(input("Nome do primeiro segundo: "))
alun3 = str(input("Nome do primeiro terceiro: "))
alun4 = str(input("Nome do primeiro quarto: "))
lista =[alun1, alun2,alun3,alun4]
esc = random.sample(lista, k=4)
print(esc)