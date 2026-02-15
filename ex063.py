ant = 0
atual = 1
fibonnaci = 0

cont = 0


t = int(input("Quantos termos você quer mostrar? "))

while cont < t:

    print(ant)
    fibonnaci = ant +  atual
    ant = atual
    atual = fibonnaci
    cont+=1