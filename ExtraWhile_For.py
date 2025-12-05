'''Cria um programa que vai fazer duas coisas diferentes:

Parte 1: Adivinhar o Número Secreto (Usando o while)
Define um número secreto entre 1 e 5.

Usa um ciclo while para pedir ao utilizador para adivinhar o número, 
repetindo até acertar.

Se o utilizador acertar, escreve 
"Acertaste! O teu número da sorte é [número secreto]!" 
e guarda esse número para a Parte 2.

Parte 2: Contagem Múltipla (Usando o for)
Usa o número da sorte acertado na Parte 1.

Usa um ciclo for para escrever no ecrã todos os múltiplos desse número, 
começando nele próprio e indo até ao 50.

No fim, escreve a mensagem "Contagem Múltipla Concluída!".'''

















# O Desafio 5 usa o ciclo while para um número indefinido de tentativas (adivinhar)
# e o ciclo for para uma repetição definida (contar múltiplos até 50).

# --- PARTE 1: Adivinhar o Número Secreto (Uso do 'while') ---
numero_secreto = 3  # O número que o utilizador tem de adivinhar
numero_da_sorte = 0
tentativa = 0

print("--- Parte 1: Adivinha o Número Secreto (1 a 5) ---")

# O ciclo 'while' repete-se ENQUANTO o número da sorte não for igual ao número secreto
while numero_da_sorte != numero_secreto:
    # Pede ao utilizador para tentar adivinhar
    tentativa = int(input("Tenta adivinhar o número (1 a 5): "))
    
    if tentativa == numero_secreto:
        # Se acertou, o número da sorte é guardado e a condição do 'while' torna-se falsa
        numero_da_sorte = tentativa
        print(f"\nAcertaste! O teu número da sorte é {numero_da_sorte}!")
    elif tentativa < 1 or tentativa > 5:
        print("O número tem de ser entre 1 e 5. Tenta novamente.")
    else:
        print("Não acertaste. Tenta novamente!")



# --- PARTE 2: Contagem Múltipla (Uso do 'for') ---
print("\n--- Parte 2: Contagem Múltipla ---")
print(f"Vamos contar os múltiplos do teu número da sorte ({numero_da_sorte}) até ao 50:")

# O ciclo 'for' percorre os números desde o número da sorte até 50 (o 51 garante que o 50 é incluído)
for num in range(numero_da_sorte, 51):
    # Verifica se o número atual é um múltiplo do número da sorte (resto da divisão é 0)
    if num % numero_da_sorte == 0:
        print(num, end=' ') # Escreve o número na mesma linha

print() # Nova linha
print("Contagem Múltipla Concluída!")