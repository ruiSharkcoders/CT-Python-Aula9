

"""Cria um programa que peça ao utilizador um número.
O programa deve usar um ciclo for para verificar todos os divisores desse número.

Sempre que encontrar um divisor, o programa deve mostrá-lo no ecrã e contar mais um divisor.

No final:

Se o número tiver exatamente 2 divisores, deve dizer que o número é primo.

Caso contrário, deve dizer que não é primo."""


a= int(input('Entre com o numero: '))
b=0
for x in range (1,a+1,1):
    if a % x == 0:
        b+=1
        print(x, end=' ')

if b>2:
    print()
    print('O número',a,'foi divisível',b,'vezes!')
    print(a, 'não é um número primo')
else:
    print()
    print('O número', a, 'foi divisível', b, 'vezes!')
    print(a, 'é um número primo')
