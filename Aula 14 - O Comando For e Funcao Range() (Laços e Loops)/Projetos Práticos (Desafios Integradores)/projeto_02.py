# PROJETO 02: TESTE DE CONECTIVIDADE EM LOTE (PING SWEEP AUTOMATIZADO)

# DEFINA UM PREFIXO PARA SER AVALIADO
pre_fixo_rede = "192.168.19. "

# INICIALIZE CONSTANTES PARA ACUMULAREM VALORES
HOSTS_ATIVOS = 0
HOSTS_COM_FALHAS = 0

# INICIE O LAÇO
for i in range(1, 16):
    # SOLICITE O NÚMERO FINAL DO OCTETO
    print(f"Realizado teste de pre-fixo com o número final de octeto: 192.168.19.{i}")
    
    # INFORME A LATÊNCIA DE REDE
    ms = int(input("Informe a latência de rede: "))
    # INFORME A PORCETAGEM DE REDE
    porcentagem = int(input("Informe a porcentagem de rede: "))
    
    # SE A PORCENTAGEM FOR MAIOR OU IGUAL A 100
    if porcentagem >= 100:
        print(f"Este host {pre_fixo_rede}{i}, constatou falha após o teste!") # IMPRIMI A MENSAGEM QUE O DETERMINADO HOST CONSTATOU ERRO
        HOSTS_COM_FALHAS += 1 # ACUMULA +1 EM HOSTS_COM_FALHAS
    
    # SE LATENCIA FOR MAIOR OU IGUAL A 100 OU PORCETAGEM FOR MAIOR QUE 0
    elif (ms >= 100 ) or porcentagem > 0:
        # ESTE PREFIXO RESPONDEU AOS TESTE, PORÉM COM DEGRADAÇÃO DURANTE AS CONEXÕES
        print(f"Este host {pre_fixo_rede}{i}, respondeu aos teste, porém ocorreu grande degradação durante a conexão!")
        HOSTS_ATIVOS += 1 # ACUMULA +1 EM HOSTS_ATIVOS
        
    else:
        # SE NÃO, ELE OBTEVE 100% NOS TESTES
        print("Obteve 100% de respostas e sem falhas")
        
        HOSTS_ATIVOS += 1 # ACUMULA +1 EM HOSTS_ATIVOS

# IMPRIMINDO AS MENSAGENS
print(f"O total de hosts ativos foi: {HOSTS_ATIVOS}")

print(f"O total de hosts com falhas foi: {HOSTS_COM_FALHAS}")

print(f"O total de latência foi de: {ms}")

print(f"A porcetagem de perda de pacote foi de: {porcentagem}")