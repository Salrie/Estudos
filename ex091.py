import random
import time
import operator

jogo = dict()

for c in range(1,5):
    jogo[f"Jogador {c}"] = random.randint(0,10)

print("Valores sorteados:")

for k,v in jogo.items():
    print(f"{k} tirou {v} no dado")
    time.sleep(1)

ranking = sorted(jogo.items(), key=operator.itemgetter(1), reverse=True)
print("-=" * 30)
print("== ranking dos jogaadores ==")
for i,v in enumerate(ranking):
    print(f"  {i+1} lugar: {v[0]} com {v[1]}.")
    time.sleep(1)
