while True:
    tab = int(input("Digite um valor para a tabuada: "))
    if tab < 0:
        break
    for c in range (1,11):
        calc = tab * c 
        print(calc)

print("Programa encerrado")