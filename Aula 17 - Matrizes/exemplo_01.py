# EXEMPLO 01:

# CRIANDO UMA LISTA DE LISTAS (MATRIZ)
mat = [
    [1, 2, 3], # SUB LISTAS
    [4, 5, 6],
    [7, 8, 9]
]


# IMPRIMINDO OS ELEMENTOS DA PRIMEIRA LINHA
print("ELEMENTOS DA PRIMEIRA LINHA")
for elem in mat[0]:
    print(elem, end=" ")
print()
# elem -> VAI PERCORRER ITEM POR ITEM NA SUB LISTA
# mat[0] -> VAI IMPRIMIR TODOS OS ELEMENTOS QUE ESTÃO NO INDICE 0 (HORIZONTAL): 1, 2, 3




# IMPRINDO TODOS OS ELEMENTOS DA MATRIZ
print("ELEMENTOS DA SEGUNDA LINHA")
for linha in mat: # PARA CADA LINHA EM MAT
    for elem in linha: # PARA CADA ELEMENTO DA LINHA
        print(elem, end=" ")
    print()