# EXERCICIO 07:

# DECLARE UMA MATRIZ DE 3X3
mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# INICIALIZE UMA VARIAVEL CONTADORA PARA ACUMULAR OS NÚMEROS PARES
contador_pares = 0

for linha in mat:               # PERCORRA CADA LINHA DA MATRIZ
    for elem in linha:          # PERCORRA CADA ELEMENTO DAS LINHAS
        if elem % 2 == 0:       # SE ELEMENTO DIVIDIDO POR 2, FOR IGUAL A ZERO
            contador_pares += 1 # ACUMULA O CONTADOR DE NÚMEROS PARES

# IMPRIMA O ENUNCIADO COM O RESULTADO DOS NÚMEROS PARES
print(f"A quantidade de números pares encontrados na matriz foi {contador_pares}")