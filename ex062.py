cont = 0
pa = 0
continuar = 1

pt = int(input("Digite o primeiro termo: "))
r = int(input("Digite a razão: "))
cont=+ 1

while cont != 11:
    pa = pt + (cont-1)*r
    print(pa, end =' ')
    cont +=1
    
while continuar != 0:
    continuar = int(input("\nQuantos termos você quer mostrar a mais? "))
    continuar = cont+ continuar

    while cont != continuar:
        pa = pt + (cont-1)*r
        print(pa, end =' ')
        cont +=1
