dados = dict()

dados["nome"] = str(input("Digite seu nome: "))
dados["idade"] = int(input("Digite o ano de nascimento: "))
dados["idade"] =  2026 - dados["idade"]  

dados["ctps"] = int(input("Carteira de trabalho(0 não tem): "))
if dados["ctps"] != 0:
    dados["contratação"] = int(input("Ano de contratação: "))
    dados["salario"] = float(input("Qual seu salario: "))
    dados["aposentadoria"] = dados["idade"] + (dados["contratação"] + 35) - 2026
    for k,v in dados.items():
        print(f"{k} tem valor {v}")

print(dados)

