aluno = list()

while True:
    nome = str(input("Digite seu nome:"))
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))
    media = (nota1+nota2) / 2
    aluno.append([nome,[nota1,nota2],media])


    continuar = str(input("Quer continuar? [S/N]")).upper()
    if continuar == "N":
        break


print("-=" * 30)
print(f"{"No.":<4}{"NOME":<10}{"MÉDIA":>8}")
print("-"*26)

for i, a in enumerate(aluno):
    print(f"{i:<4}{a[0]:<10}{a[2]:>8.1f}")

while True:
    print("-"*35)
    opc = int(input("Mostrar notas de qual aluno? (999 cancela)"))
    if opc == 999:
        break
    if opc <= len(aluno) -1:
        print(f"Notas de {aluno[opc][0]} são {aluno[opc][1]}")
