# EXERCÍCIO 10: ENCERRAR LEITURA APÓS PALAVRA DE SAÍDA

# INICIE UMA VARIAVÉL BOOLEANA EM FALSE
interrompido = False

# CRIE UM LAÇO PARA PERCORRER DE 1 A 6, CASO ELE NÃO SEJA INTERROMPIDO
for i in range(1, 6):
    
    # PEÇA PARA DIGITAR O COMANDOS
    comando = input("Digite um comando: ").lower().strip()
    
    # SE COMANDO FOR IGUAL A SAIR
    if comando == "sair":
        # IMPRIMI QUE O PROGRAMA SERÁ ENCERRADO
        print("Este programa será encerrado")
        # INTERROMPIDO FICA VERDADEIRO
        interrompido = True
        # AQUI O PROGRAMA E ABORTADO TOTALMENTE
        break

# SE ELE NÃO FOR ABORTADO
if not interrompido:
    # EMITE A SEGUINTE MENSAGEM
    print("Este programa terminou sem interrupção manual")