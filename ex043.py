peso = float(input("Qual seu peso: "))
altura = float(input("Qual sua altura: "))
imc = peso / (altura ** 2)
print(f"seu IMC: {imc:.2f}")

if imc < 18.5:
    print("Abaixo do peso")
elif imc >= 18.5 and imc < 25:
    print("Ideal")
elif imc >= 25 and imc < 30:
    print("sobrepeso")
elif imc >= 30 and imc < 40:
    print("Obesidade    ")
else:
    print("obesidade morbida")