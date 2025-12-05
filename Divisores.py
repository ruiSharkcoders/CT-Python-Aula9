"""Cria um programa que peça ao utilizador um número.
O programa deve usar um ciclo for para verificar todos os divisores desse número.

Sempre que encontrar um divisor, o programa deve mostrá-lo no ecrã e contar mais um divisor."""

a= int(input('Escolhe um numero para saber os divisores: '))
for x in range (1,a+1,1):
    if a % x == 0:
        print(f"Um dos divisores de {a} é {x}\n")