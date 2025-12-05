"""Cria um programa que peça ao utilizador dois números: um número inicial e um número final.
De seguida, o programa deve usar um ciclo for para mostrar todos os números pares entre esses dois valores (incluindo os limites).

No fim, o programa deve escrever a mensagem “FIM”."""

a= int(input('Entre com o primeiro numero: '))
b= int(input('Entre com o segundo numero: '))

for x in range (a,b+1):
    if x % 2 == 0:
        print(x, end=' ')

print()
print('FIM')