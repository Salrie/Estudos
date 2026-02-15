s = 0
for c in range (0,501):
    if c / 2 and c % 2 == 1 and c * 3 and c % 3 == 0:
        s = c+ s
print(s)