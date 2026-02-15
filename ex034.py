sal = float(input("Digite seu salario: "))
if sal > 1250.00:
    calc = sal + (sal * 0.10)
    print(f"seu salario agora é {calc:.2f}")
else:
    calc = sal + (sal * 0.15)
    print(f"seu salario agora é {calc:.2f}")   