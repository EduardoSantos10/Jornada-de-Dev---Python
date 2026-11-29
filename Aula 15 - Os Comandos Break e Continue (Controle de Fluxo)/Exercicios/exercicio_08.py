# EXERCICIO 08: INTERROMPER POR LIMITE DE ERROS CONSECUTIVOS

# INICIALIZE O CONTADOR
cont = 0

# DECLARE A VARIÁVEL "INTERROMPID" E INICIE EM FALSE
interrompido = False

# INICIE O LAÇO PARA PERCORRER DE 1 ATÉ 11
for i in range(1, 11):
    
    # SOLICITE UM NÚMERO
    num = int(input("Digite um número: "))
    
    # SE ESSE NÚMERO FOR DIFERENTE DE 3
    if num != 3:
        cont += 1 # ACUMULE NO CONTADOR
    else: # SE NÃO
        cont = 0 # ELE É ACRESCENTADO 0
        
        # SE CONTADOR FOR IGUAL A 3
    if cont == 3:
        
        # IMPRIME QUE ATINGIU O TOTAL DE FALHAS ACUMULADAS E O PROGRAMA FOI INTERROMPIDO
        print(f"Total de falhas acumuladas: {cont}, programa interrompido!")
        interrompido = True # INTERROMPIDO FICA TRUE
        break # O COMANDO BREAK ENTRA EM AÇÃO
# SE ELE NÃO FOR INTERROMPIDO
if not interrompido:
    # PROGRAMA ENCERRADO COM SUCESSO, E IMṔRIMI A QUANTIDADE DE ERROS
    print(f"Programa encerrado com sucesso, houve apenas {cont} erros!")
