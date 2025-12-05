'''Cria um programa que tem uma lista secreta de alguns países da Europa.

O programa deve:

Pedir ao utilizador (a ti!) que escolha um país da Europa e o escreva.

Dar-te 3 tentativas para acertares num dos países da lista secreta.

Se acertares num país da lista (mesmo que seja na primeira ou segunda tentativa), deve aparecer a mensagem "Parabéns!" e o programa para de imediato.

Se o país que escolheste não estiver na lista secreta, deve aparecer a mensagem "Não há este país na lista" e podes tentar novamente (até um máximo de 3 vezes).'''


paises = ['França', 'Portugal', 'Espanha', 'Italia', 'Alemanha']

for x in range(3):
    escolha = input('Escolha um país da Europa: ')
    if escolha in paises:
        print('Parabens!')
        break
    else:
        print('Não há este pais na lista')