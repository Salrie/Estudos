extenso = ("zero","um","dois","tres","quatro","cinco","seis","sete","oito","nove","dez","onze","doze","treze","catorze ","quinze","dezesseis ","dezessete","dezoito","dezenove","vinte")

numero = int(input("Digite um numero entre 0 e 20: "))

while numero < 0  or numero > 20:
    numero = int(input("Tente novamente. Digite um numero entre 0 e 20: "))
    
print(extenso[numero])