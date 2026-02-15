totmenor = 0
totmaior = 0

for c in range(1,8):
    ano = int(input(f"Em que ano a {c} pessoa nasceu: "))
    if ano <= 2007:
        totmaior = totmaior + 1
    else:
        totmenor = totmenor + 1

print(f"Tivemos {totmaior} maiores de idade e {totmenor} menor de idade")