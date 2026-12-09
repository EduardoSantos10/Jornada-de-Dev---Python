# EXERCICIO 10: BUSCA COM FLAG EM MATRIZ

# DECLARE UMA MATRIZ DE 3X3
mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# PEÇA UM NÚMERO
num = int(input("Informe um número: "))

# INICIE A FLAG ENCONTRADO EM FALSE
encontrado = False

# PARA PERCORRER CADA LINHA EM MAT
for linha in mat:
    for elem in linha: # PARA PERCORRER CADA ELEMENTO EM LINHA
        if elem == num: # SE ELEMENTO DENTRO DA MATRIZ, FOR IGUAL A NUMERO DIGITADO
            encontrado = True # ENCONTRADO VIRA VERDADEIRO
        break # ELE PAUSA O PROGRAMA
    
if encontrado: # SE ENCONTRADO
    
    # ELE IMPRIMI A SEGUINTE MENSAGEM QUE ACHOU O NUMERO NA MATRIZ
    print(f"O seguinte numero {num}, está na matriz")

else: # SE NÃO, ELE IMPRIMI QUE O NÚMERO NÃO FOI ENCONTRADO
    print("Número não encontrado...")