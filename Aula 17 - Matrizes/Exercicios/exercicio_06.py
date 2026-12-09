# EXERCICIO 06: MAIOR E MENOR VALOR DA MATRIZ

# DECLARE UMA MATRIZ 3X3 (COM NUMEROS ALEATÓRIOS)
mat = [
    [-9, 2, 3],
    [4, 0, -5],
    [7, -1, 9]
]

# INICIALIZE A VARIAVEL MAIOR COM O PONTO DE PARTIDA DA MATRIZ
maior = mat[0][0]

# INICIALIZE A VARIAVEL MENOR COM O PONTO DE PARTIDA DA MATRIZ
menor = mat[0][0]

for linha in mat: # PERCORRA CADA LINHA DA MATRIZ
    for elem in linha: # PERCORRA CADA ELEMENTO DA LINHA DA MATRIZ
        
        if elem > maior: # SE ELEMENTO FOR "MAIOR" QUE O INDICE 0 DA MATRIZ
            maior = elem # A VAR "MAIOR" RECEBE O MAIOR NÚMERO
        
        if elem < menor: # SE ELEMENTOS FOR "MENOR" QUE O INDICE DA MATRIZ
            menor = elem # A VAR "MENOR" RECEBE O MENOR INDICE
            

# IMPRIMA CADA RESULTADO CORRESPONDENTE
print(f"O maior número desta matriz é o {maior}")

print(f"O menor numero desta matriz é o {menor}")