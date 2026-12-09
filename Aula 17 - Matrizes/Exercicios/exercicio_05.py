# EXERCICIO 05: SOMA DE TODOS OS ELEMENTOS

# DECLARE UMA MATRIZ 3X3
mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# INICIALIZE UMA VARIAVEL ACUMULADORA DE SOMA
soma = 0


for linha in mat:      # PERCORRA CADA LINHA DA MATRIZ
    for elem in linha: # PERCORRA CADA NUMERO DENTRO DA LINHA
        soma += elem   # ACUMULE O VALOR (A CADA GIRO)

# EXIBA A SOMA DE TODOS OS ELEMENTOS
print(f"A soma total de todos os elementos é {soma}")

