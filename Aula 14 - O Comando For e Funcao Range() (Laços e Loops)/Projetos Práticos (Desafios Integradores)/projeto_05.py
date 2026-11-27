# PROJETO 05: SIMULADOR DE AUTENTICAÇÃO SHH

# DEFINA O NOME DO SEU SERVIDOR
servidor = "srv-ssh-01"

# DEFINA AS CONSTANTES PARA ACUMULAR VALORES
ACESSOS_VALIDOS = 0
FALHA_AUTENTICACAO = 0

# CONTADOR DE FALHAS
falhas_consc = 0

# INICIO DO LAÇO
for i in range (1, 7):
    print(f"Tentativa de Login ...{i}")
    
    # SOLIICITE UM CÓDIGO DE STATUS AO USUÁRIO
    status = int(input("Informe um número de status: "))
    
    # SE STATUS FOR IGUAL A 3 EM TODAS AS TENTATIVAS
    if status == 3:
        print("Sucesso") # IMPRIME SUCESSO
        ACESSOS_VALIDOS += 1 # ACUMULA EM ACESSOS VÁLIDOS
        falhas_consc = 0 # ZERA AS FALHAS
    
    # SE STATUS TIVER PELO MENOS UM DÍGITO 6 NAS TENTATIVAS
    elif status == 6:
        print("Falha de acesso") # IMPRIME FALHA DE ACESSO
        FALHA_AUTENTICACAO += 1 # ACUMULA EM FALHA DE AUTENTICAÇÃO
        falhas_consc += 1 # ACUMUMA EM FALHA CONSECUTIVA
            
    else: # SE NÃO
        print("Erro... Tente novamente!") # MENSAGEM DE ERRO
        falhas_consc += 1
        FALHA_AUTENTICACAO += 1
    
    # FORA DO PRIMEIRO IF    
    if falhas_consc == 3: # CASO AS FALHAS SEJA IGUAL A 3
        print("Bloqueio por tentativas de força bruta!") # BLOQUEIO POR TENTATIVA DE FORÇA BRUTA
        break
        
# IMPRIME A MENSAGEM COM OS RESULTADOS
print(f"O servidor {servidor}, teve: {ACESSOS_VALIDOS} acessos válidos, {FALHA_AUTENTICACAO} falhas de autenticação e {falhas_consc} falhas consecutivas.")