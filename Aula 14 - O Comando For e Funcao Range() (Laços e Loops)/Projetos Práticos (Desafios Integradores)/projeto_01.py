# PROJETO 01: SIMULADOR DE VARREDURAS DE PORTA DE REDE

# DECLARANDO O ENDEREÇO ALVO
endereco_alvo = "192.168.19.56"

# CRIANDO A CONSTANDO PARA FAZER ACUMULAR O TOTAL DE PORTAS ABERTAS
PORTAS_ABERTAS = 0

# CRIANDO CONSTANTES ACUMULADORAS PARA VERIFICAR A QUANTIDADE TOTAL DOS SEGUINTES SERVIÇOS
SSH = 0
HTTP = 0
HTTPS = 0

# CRIAÇÃO DO LAÇO FOR PARA VERIFICAR PORTA POR PORTA
for i in range(20, 61):
    print(f"Verificando a porta: {i}")
    
    # SE O CONTADOR FOR MAIOR OU IGUAL A 20 E 45, EXIBA:
    if i >= 20 and i <= 45:
        print(f"A porta {i} está ABERTA!")
        PORTAS_ABERTAS += 1 # ACUMULE O TOTAL
    else:
        print(f"A porta {i} está FECHADA!") # SE NÃO, PORTA FECHADA

    # SE O ACUMULADOR FOR IGUAL A 20 E 29
    if i == 20 or i== 29:
        print("Porta SSH") # PORTA SSH
        SSH += 1 # ACUMULE NA CONSTANTE
        
    elif i == 30 or i == 37:
        print("Porta HTTP")
        HTTP += 1
        
    elif i == 38 or i == 45:
        print("Porta HTTPS")
        HTTPS += 1
        
    else: # CASO CONTRÁRIO, ESTE SERVIÇO ESTÁ INDISPONÍVEL NO MOMENTO
        print("Serviço indisponível para esta porta no momento!")
    
# EXIBINDO MENSAGENS
print(f"Analisando o endereço alvo: {endereco_alvo}. Tem um total de {PORTAS_ABERTAS} portas abertas!")
print(f"Tem um total de portas SSH: {SSH}")
print(f"Tem um total de portas HTTP: {HTTP}")
print(f"Tem um total de portas HTTPS: {HTTPS}")