aluno = {}

aluno["Nome"] = str(input("Nome do aluno: "))
aluno["Média"] = float(input(f"Qual a media de {aluno["Nome"]}: "))

if aluno["Média"] >= 7:
    aluno["Situação"] = "Aprovado"
elif  5 <= aluno["Média"] < 7: 
    aluno["Situação"] = "Recuperação"
else:
    aluno["Situação"] = "Reprovado"

    for k,v in aluno.items():
        print(f"o {k} está {v}")