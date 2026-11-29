# EXERCICIO 06: PARAR AO ENCONTRAR UM VALOR SENTINELA

# INICIE UMA LISTA VAZIA
lis = [] 

# INICIE O LAÇO PARA CONTAR DE 1 ATE 6
for i in range(1, 6):
    
    # SOLICITE O NUMERO AO USUÁRIO
    numero = int(input("Digite um número: "))
    
    # SE NÚMERO DIGITADO FOR IGUAL -1
    if numero == -1:
        break # COMANDO PAUSAR TOTALMENTE AS INSTRUÇÕES DO PROGRAMA
    
    # SE NUMERO FOR MAIOR QUE -1
    if numero > -1:
        lis.append(numero) # VOCÊ ADICIONA O NÚMERO DIGITADO NA LISTA
    
print(f"O números digitados foram: {lis}") # VOCÊ IMPRIMI AS LISTAS DIGITADAS