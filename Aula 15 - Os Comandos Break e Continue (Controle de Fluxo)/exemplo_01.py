# EXEMPLO 01:

# LAÇO PARA IMPRIMIR DE 1 ATÉ 10
for i in range(1, 11):
    # SE O CONTADOR (I) FOR IGUAL A 5:
    if i == 5:
        continue # O COMANDO "CONTINUE" ABORTAR A ITERAÇÃO ATUAL E SALTA PARA A PRÓXIMO ITERAÇÃO
    print(f"Número imprimido: {i}") # NÚMEROS IMPRESSOS
    
# NESSE CASO ELE NÃO IRÁ IMPRIMIR O NÚMERO 5