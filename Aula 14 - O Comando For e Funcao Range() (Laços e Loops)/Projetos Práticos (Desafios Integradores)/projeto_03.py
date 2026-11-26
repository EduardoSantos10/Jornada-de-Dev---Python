# PROJETO 03: RELATÓRIO DE USO DE CPU MULTI-CORE

# DEFINA UM NOME AO SERVIDOR
servidor = input("Defina um nome ao servidor: ")

# INICIE UM ACUMULADOR DE SOMA (CALCULAR O PERCENTUAL DE USO DOS NÚCLEOS)
SOMA = 0

# INICIALIZE 3 VÁRIAVEIS PARA ACUMULAR A QUANTIDADE DE SERVIDORES EM ALERTAS, NORMAIS E CRÍTICOS
NUCLEOS_CRITICOS = 0

NUCLEOS_ALERTAS = 0

NUCLEOS_NORMAIS = 0


# INICIO DO LAÇO PARA AVALIAR OS NÚCLEOS
for i in range(1, 9):
    print(f"Verificação do nucleo {i}") # MOSTRANDO QUAL NÚCLEO ESTÁ SENDO AVALIADO
    
    # SOLICITE O PERCENTUAL DE CADA NÚCLEO
    percentual = int(input(f"Informe o percentual do seguinte nucleo {i}: "))
    
    # ACUMULE ESTE PERCENTUAL EM UMA VÁRIAVEL
    SOMA += percentual
    
    # AQUI ELE IRÁ AVALIAR SE PERCENTUAL É MAIOR OU IGUAL E 85, OU IGUAL A 95
    if percentual >= 85 or percentual == 95:
        print(f"Núcleo do servidor {i} está com uso de {percentual}%. CRÍTICO")
        NUCLEOS_CRITICOS += 1 # CASO SEJA, ELE ACUMULA EM NÚCLEOS_CRITICOS
    
    # AQUI ELE IRÁ VERIFICAR SE PERCENTUAL É MENOR OU IGUAL A 84 E MAIOR OU IGUAL 50    
    elif percentual <= 84 and percentual >= 50:
        print(f"Núcleo do servidor {i} está com uso de {percentual}%. ALERTA")
        NUCLEOS_ALERTAS += 1 # ACUMULADO NA VARÍAVEL ACUMULADORA
        
    else: # CASO NENHUMA DESSAS CONDIÇÕES SEJAM ATENDIDAS, ELE CAI NO ELSE, COMO NORMAL
        print(f"Núcleo do servidor {i} com uso {percentual}%. NORMAL")
        NUCLEOS_NORMAIS += 1 # ACUMULADO NA VAR NUCLEOS_NORMAIS
        
# CALCULO DA SOMA DE PORCENTAGEM DOS NÚCLEOS COM O NÚMERO DE NÚCLEOS = 8
media = SOMA / 8

# IMPRIMINDO MENSAGENS
print(f"O servidor {servidor}, está com a média de uso em {media}")
print(f"A quantidade de núcleos em nível crítico é: {NUCLEOS_CRITICOS}")
print(f"A quantidade de núcleos em alerta é {NUCLEOS_ALERTAS}")
print(f"A quantidade de núcleos em normalidade é: {NUCLEOS_NORMAIS}")