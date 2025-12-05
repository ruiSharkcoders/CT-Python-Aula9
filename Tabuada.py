'''O teu objetivo é criar uma máquina de calcular que escreve a tabuada completa de um número!

Cria um programa que:

Peça ao utilizador (a ti) para escolher um número inteiro qualquer.

De seguida, o programa deve usar um ciclo for para escrever a tabuada completa desse número (de 1 a 10).

O resultado deve ser mostrado com o formato: "[número] x [multiplicador] = [resultado]"'''

n = int(input('Entre com o número desejado: '))
for x in range(1,11):
    print('{} x {} = {}'.format(n,x,n*x))