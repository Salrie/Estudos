tot = 0

num = int(input("Digite um numéro: "))
for c in range (1,num+1):
    if num % c == 0:
        tot  += 1
        print(tot)
    else:
        print(c+1)
