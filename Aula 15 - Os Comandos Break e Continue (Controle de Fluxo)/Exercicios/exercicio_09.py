# EXERCICIO 09: PARAR AO ESTOURAR UM ORÇAMENTO OU LIMITE

# INICIE O ACUMULADOR PARA GUARDAR OS NÚMEROS DIGITADOS
acumulador = 0

# DEFINA O TETO MÁXIMO DO VALOR
limite = 500

# INICIE A VARÁVEL BOOLEANO EM FALSE
estourou = False

# INICIE O LAÇO PARA PERCORRER DE 1 ATÉ 8
for i in range(1, 8):
    # SOLICITE O VALOR
    total = int(input("Informe um valor R$: "))
    
    # A CADA VALOR DIGITADO, INCREMENTE NA VÁRIAVEL "ACUMULADOR"
    acumulador += total
    
    # SE ACUMULADOR FOR MAIOR OU IGUAL A LIMITE
    if acumulador >= limite:
        # IMPRIME A MENSAGEM QUE O TETO FOI ATINGIDO COM O VALOR
        print(f"Teto de valor atingido em R${acumulador}")
        estourou = True # ESTOUROU FICA EM TRUE
        break # AQUI O PROGRAMA ABORTA IMEDIATAMENTE

# SE CASO ELE NÃO ESTOURAR
if not estourou:
    # IMPRIMI QUE ELE FOI ENCERRRADO SEM ESTOURAR OS LIMITES
    print("Programa foi encerrado sem estourar o limite!")