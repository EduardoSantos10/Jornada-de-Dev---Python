# EXERCICIO 09: FILTRANDO PARES

# CRIE E INICIALIZE A LISTA DE NUMEROS PARA SEREM VERIFICADOS
lista = [1, 2, 3, 4, 5, 6, 7, 8]

# CRIE UMA LISTA VAZIA
pares = []

# CRIE UM LAÇO PARA PERCORRER A LISTA
for num in lista:
    # SE NUM DIVIDO POR 2 FOR IGUAL A 0
    if num % 2 == 0:
        # ADICIONE ESTE NUMERO A LISTA DE PARES
        pares.append(num)
    
# IMPRIMA A QUANTIDADE DE NUMEROS ENCONTRADOS
print(f"A quantidade de numeros pares encontrados foram: {len(pares)}")

# IMPRIMA A LISTA PREENCHIDA
print(f"Os numeros pares encontrados foram: {pares}")