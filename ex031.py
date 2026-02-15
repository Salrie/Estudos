km = int(input("Quantos kms? "))
if km > 200:
    calc = km * 0.45
    print(f"A viagem ficara {calc}")
else:
    calc = km * 0.50
    print(f"A viagem ficara {calc}")    