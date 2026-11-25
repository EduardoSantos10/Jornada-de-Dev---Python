# PROJETO 02: TESTE DE CONECTIVIDADE EM LOTE (PING SWEEP AUTOMATIZADO)

pre_fixo_rede = "192.168.19. "

HOSTS_ATIVOS = 0

HOSTS_COM_FALHAS = 0

for i in range(1, 16):
    print(f"Realizado teste de pre-fixo com o número final de octeto: 192.168.19.{i}")
    
    ms = int(input("Informe a latência de rede: "))
    porcentagem = int(input("Informe a porcentagem de rede: "))
    
    if porcentagem >= 100:
        print(f"Este host {pre_fixo_rede}{i}, constatou falha após o teste!")
        HOSTS_COM_FALHAS += 1
    
    elif (ms >= 100 ) or porcentagem > 0:
        print(f"Este host {pre_fixo_rede}{i}, respondeu aos teste, porém ocorreu grande degradação durante a conexão!")
        HOSTS_ATIVOS += 1
        
    else:
        print("Obteve 100% de respostas e sem falhas")
        
        HOSTS_ATIVOS += 1

        
print(f"O total de hosts ativos foi: {HOSTS_ATIVOS}")

print(f"O total de hosts com falhas foi: {HOSTS_COM_FALHAS}")

print(f"O total de latência foi de: {ms}")

print(f"A porcetagem de perda de pacote foi de: {porcentagem}")