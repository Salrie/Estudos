cont = 0
pa = 0

pt = int(input("Digite o primeiro termo: "))
r = int(input("Digite a razão: "))
cont=+ 1

while cont != 11:
    pa = pt + (cont-1)*r
    print(pa, end =' ')
    cont +=1