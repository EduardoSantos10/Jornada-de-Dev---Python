# EXERCICIO 08: SOMA DE UMA LINHA ESPECÍFICA

# DECLARE UMA MATRIZ DE 3X3
mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# CRIE UM ACUMULADOR PARA RECEBER OS ELEMENTOS
soma_linha = 0

# CRIE O LAÇO PARA ELEMENTO PERCORRER O ÍNDICE 1 (MAT[1])
for elem in mat[1]:
    soma_linha += elem # A CADA GIRO, ACUMULE E SOME O NÚMERO COM O ANTERIOR
        
# IMPRIMA A MENSAGEM COM O RESULTADO
print(f"A soma dos elementos do índice 1 é {soma_linha}")