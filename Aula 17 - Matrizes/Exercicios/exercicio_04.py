# EXERCICIO 04: EXIBIÇÃO EM FORMATO DE GRADE

# DECLARE UMA MATRIZ 3X3
mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# IMPRIMA DENTRO DE FOR ANINHADOS
for linha in mat:            # A CADA LINHA DENTRO DE MAT
    for elem in linha:       # A CADA ELEM DENTRO DE LINHA
        print(elem, end=" ") # IMPRIMA O ELEMENTO
    print()