import random
import time

opcoes = ["pedra", "papel", "tesoura"]

computador1 = random.choice(opcoes)
computador2 = random.choice(opcoes)

print("Computador 1 escolheu:", computador1)
time.sleep(1)

print("Computador 2 escolheu:", computador2)

if computador1 == computador2:
    print("Empate")

elif (
    (computador1 == "pedra" and computador2 == "tesoura") or
    (computador1 == "papel" and computador2 == "pedra") or
    (computador1 == "tesoura" and computador2 == "papel")
):
    print("Computador 1 venceu")

else:
    print("Computador 2 venceu")