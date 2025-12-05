'''Imagina que estás a ajudar a organizar uma competição de levantamento de pesos! Precisas de um programa para descobrir o maior e o menor peso que cinco atletas conseguiram levantar.

Cria um programa que:

Peça ao utilizador para introduzir, um de cada vez, o peso (em quilogramas) que 5 atletas levantaram.

No final de pedires os 5 pesos, o programa deve escrever:

"O número maior é: [o maior peso]"

"O número menor é: [o menor peso]"

O teu programa tem de guardar o maior e o menor peso que foram introduzidos até aquele momento, à medida que os 5 pesos são pedidos.'''

maior = 0
menor = 0

for n in range(1,6):
    num = int(input('Entre com o {}º peso: '.format(n)))
    if n == 1:
        maior = menor = num
    if num > maior:
        maior = num
    if num < menor:
        menor = num

print()
print("O número maior é:",maior)
print("O número menor é:",menor)