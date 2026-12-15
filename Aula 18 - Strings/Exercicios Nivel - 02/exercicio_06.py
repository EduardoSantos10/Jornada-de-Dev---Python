# EXERCICIO 06: FILTRANDO APENAS LETRAS E DIGITOS

# DECLARE UMA STRING ALEATÓRIA
frase = "cod3_2026!"

# CRIE UM CONTADOR PARA ACUMULAR AS LETRAS
letras = ""

# CRIE UM CONTADOR PARA ACUMULAR OS NÚMEROS
digitos = ""

# CRIE UM LAÇO PARA PERCORRER LETRA EM FRASE
for letra in frase:
    # SE O GIRO VIER UMA LETRA, ELE VIRA VERDADEIRO
    if letra.isalpha() is True:
        # LETRA É ACUMULADA NO CONTADOR
        letras += letra
    # SE O GIRO VIER UM DIGITO, ELE VIRA VERDADEIRO
    elif letra.isdigit() is True:
        # LETRA É ACUMULADO EM DIGITO
        digitos += letra
        
        
# IMPRIMA AS MENSAGEM COM OS CARACTERES ACUMULADOS
print(f"As letras filtradas na frase é {letras}")
print(f"Os digitos filtrados na frase é {digitos}")