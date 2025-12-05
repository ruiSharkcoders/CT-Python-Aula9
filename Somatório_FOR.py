'''Vamos criar um programa que soma todos os números inteiros desde o 1 até um número que tu escolheres.
Cria um programa que:
Peça ao utilizador para introduzir o número final da soma (por exemplo, se introduzires o 5, a soma será $1 + 2 + 3 + 4 + 5$).
De seguida, o programa deve usar um ciclo for para somar todos os números desde o 1 até ao número que escolheste.
Enquanto faz a soma, o programa deve escrever cada número que está a ser somado, na mesma linha, separado por um espaço.
No fim, o programa deve escrever a mensagem "A soma de todos os números é [o resultado da soma]".'''

n = int(input("Digite o número de termos: "))
soma = 0
for x in range(1, n + 1):
    soma += x
    print(x,end=' ')

print()
print('A soma de todos os números é',soma)