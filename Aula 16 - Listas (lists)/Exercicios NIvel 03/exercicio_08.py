# EXERCICIOS 08: MAIOR E MENOR

# INICIALIZE UMA LISTA COM NÚMEROS NEGATIVOS E POSITIVOS
lista = [-2, -1, 0, 1, 2]

# INCIALIZE A VARIAVEL "MENOR" COM O PONTO DE PARTIDA NA LISTA 0
menor = lista[0]

# INCIALIZE A VARIAVEL "MAIOR" COM O PONTO DE PARTIDA NA LISTA 0
maior = lista[0]

# CRIE O LAÇO PARA PERCORRER A LISTA
for i in lista:
    
    # SE I FOR MAIOR QUE A VAR "MAIOR"
    if i > maior:
        maior = i # "MAIOR" RECEBE O MAIOR NUMERO
        
    # SE I FOR MENOR QUE A VAR "MENOR"
    if i < menor:
        menor = i # MENOR RECEBER O MENOR NUMERO
        
# IMPRIMINDO AS MENSAGEM E MOSTRANDO O MAIOR E O MENOR NUMERO
print(f"O maior numero desta lista é o {maior}")
print(f"O menor numero desta lista é o {menor}")