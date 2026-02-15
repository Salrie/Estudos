frase = str(input("Digite uma frase: ")).lower()
print(f"A letra A aparece {frase.count("a")} vezes")
print(f"A letra A aparece pela primeira vez na posição {frase.find("a")}")
print(f"A letra A aparece pela ultima vez na posição {frase.rfind("a")}")
