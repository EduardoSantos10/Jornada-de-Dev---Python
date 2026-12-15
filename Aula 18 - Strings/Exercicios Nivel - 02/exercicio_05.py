# EXERCICIO 05: CONTAGEM DE ESPAÇOS E CARACTERES NÃO-ESPAÇO

# CRIE UM CONTADOR PARA ACUMULAR OS ESPAÇOS
esp = 0

# CRIE UM CONTADOR PARA ACUMULAR OS CARACTERES QUE NÃO TEM ESPAÇOS
nao_esp = 0

# PEÇA UMA FRASE
frase = input("Informe uma frase: ")

# CRIE UM LAÇO PARA PERCORRER A FRASE COM LETRA
for letra in frase:
    # SE LETRA FOR IGUAL A ESPAÇO VAZIO
    if letra == " ":
        # ACUMULE EM ESPAÇOS
        esp += 1
    else: # SE NÃO
        # ACUMULE EM NÃO ESPAÇOS
        nao_esp += 1
        

# IMPRIMA O TOTAL DE ESPAÇOS NA FRASE
print(f"O total de espaços em branco {esp}")
# IMPRIMA O TOTAL DE FRASES SEM ESPAÇOS
print(f"O total de caracteres sem espaços é {nao_esp}")