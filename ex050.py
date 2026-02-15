s = 0
for c in range (1,7):
    num = int(input("Digite um numero: "))
    if num / 2 and num % 2 == 0:
        s = s + num
print(s)