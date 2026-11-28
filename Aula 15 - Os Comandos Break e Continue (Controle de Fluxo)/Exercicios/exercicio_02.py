# EXERCICIO 02: PULAR LEITURA VAZIA OU INVÁLIDA

# CRIE UM LAÇO PARA LER DE 1 ATÉ 6
for i in range(1, 7):
    
    # SOLICITE UM NÚMERO AO COLABORADOR
    numero = input("Digite um número: ").strip() # .STRIP() -> REMOVE CARACTERES DO INICIO AO FIM EM PYTHON
    
    # SE NÃO TIVER NÚMERO
    if not numero:
        continue # ELE PULA A IMPRESSÃO
    
    # SE NÚMERO FOR IGUAL A "0"
    if numero == "0":
        continue # ELE PULA A IMPRESSÃO
    
    # AQUI ELE VAI IMPRIMIR OS NÚMEROS QUE NÃO ATENDEM AS CONDIÇÕES
    print(f"Número impresso: {numero}, a partir da sequência: {i}")