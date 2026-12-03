# EXERCICIO 04: MONTANDO UMA LISTA COM INPUT

# DECLARE UMA LISTA
itens = []

# CRIE UM LAÇO PARA CAPTAR 5 VALORES
for i in range(1, 6):
    
    # A CADA INSERÇÃO, ATRIBUA OS VALORES EM DADOS
    dado = input("Informe o nome do item: ").strip().lower()
    
    # .LOWER() -> OS CARACTERES SÃO CONVERTIDOS EM LETRAS MINUSCULAS
    # .STRIP() -> OS CARACTERES SÃO FORMATADOS DE PONTA A PONTA
    
    # INSIRA ESSES VALORES NA LISTA
    itens.append(dado)
    
# MOSTRE OS VALORES DA LISTA
print(f"Os elementos desta lista são: {itens}")