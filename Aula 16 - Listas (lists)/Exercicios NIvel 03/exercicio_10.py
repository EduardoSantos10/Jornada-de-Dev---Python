# EXERCICIO 10: BUSCA COM FLAG

# INICIALIZE UMA LISTE COM OS SEGUINTES HOSTS
hosts = ["srv-web", "srv-db", "srv-auth", "srv-backup"]

# PEÇA O NOME DO SERVIDOR A USUÁRIO
servidor = input("Informe um nome de correspondente: ").strip().lower()

# INICIE A FLAG ENCONTRADO (FALSE)
encontrado = False

# INICIE O LAÇO E PERCORRA HOSTS
for host in hosts:
    
    # SE HOST FOR IGUAL A LISTA DE SERVIDOR
    if host == servidor:
        encontrado = True # MUDE A FLAG PARA (VERDADEIRO)
        break # PAUSE O LAÇO

# SE ENCONTRADO
if encontrado:
    # IMPRIMA A MENSAGEM COM O SERVIDOR ENCONTRADO
    print(f"O seguinte hostname {servidor} está na lista de hosts")
# SE NÃO
else:
    # IMPRIMA A MENSAGEM DE NÃO ENCONTRADO
    print("Servidor não encontrado...")