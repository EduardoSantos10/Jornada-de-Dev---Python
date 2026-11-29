# EXERCICIO 07: BUSCAR UM HOST ESPECÍFICO EM UMA LISTA

# CRIE A LISTA DE SERVIDORES PARA SER VERIFICADO
hosts = ["srv-01", "srv-02", "srv-03", "srv-04", "srv-05"]

# INFORME O SERVIDOR ALVO
alvo = input("Informe o servidor alvo: ").lower()

# INICIE A VARIÁVEL "ENCONTRADO" COMO FALSE
encontrado = False

# INICIO DO LAÇO HOST PARA VERIFICAR A LISTA HOSTS
for host in hosts:

    # SE HOST FOR IGUAL AO ALVO
    if host == alvo:
        # ENCONTRADO MUDA PARA TRUE
        encontrado = True
        
        break # AQUI O PROGRAMA ABORTA TOTALMENTE
    
    # SE ENCONTRADO
if encontrado:
    # IMPRIMI A MENSAGEM "ALVO LOCALIZADO"
    print(f"Alvo localizado: {alvo}, programa encerrado!")
# SENÃO
else:
    # EMITE A MENSAGEM "ALVO LOCALIZADO"
    print("Alvo não localizado!")