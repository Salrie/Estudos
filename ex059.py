valor1 = float(input("Digite o primeiro valor: "))
valor2 = float(input("Digite o segundo valor: "))
escolha = 0

while escolha != 5:
    escolha = int(input(
'''
[1]Soma
[2]Multiplicação
[3]Maior
[4]Novos numeros
[5]Sair do programa

Escolha: '''))
    if escolha == 1:
        soma = valor1 + valor2
        print(soma)
    elif escolha == 2:
        mult = valor1 *valor2
        print(mult)
    elif escolha == 3:
        if valor1> valor2:
            print(f"{valor1} é o maior valor")
        else:
            print(f"{valor2} é o maior valor")
    elif escolha == 4:
        valor1 = float(input("Digite o primeiro valor: "))
        valor2 = float(input("Digite o segundo valor: "))