preco = float(input("Digite o valor do produto: "))
print('''a vista no dinheiro/cheque (1)
a vista no cartão (2)
2x no cartão (3)
3x no cartão ou mais (4) ''')
escolha = int(input("Qual a forma de pagamento? "))

if escolha == 1:
    desconto = preco * 0.10
    preco = preco - desconto
    print(f"sua compra ficara em R${preco:.2f}")
if escolha == 2:
    desconto = preco * 0.05
    preco = preco - desconto
    print(f"sua compra ficara em R${preco:.2f}")
if escolha == 3:
    precop = preco / 2
    print(f"sua compra sera em 2x de R${precop:.2f}, totalizando R${preco:.2f}")
if escolha == 4:
    parcelas = int(input("Quantas parcelas: "))
    juros = preco * 0.20
    juros = preco + juros
    print(f"sua compra sera em {parcelas}x de R${preco:.2f} com juros de 20% ficara em R${juros:.2f}")