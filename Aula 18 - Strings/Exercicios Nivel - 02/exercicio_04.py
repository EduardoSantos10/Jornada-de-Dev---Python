# EXERCICIO 04: CONTAGEM DE VOGAIS

# DEFINA AS VOGAIS A SER VERIFICADAS
vogais = "a", "e", "i", "o", "u"

# INFORME A FRASE PARA SER VERIFICADA
frase = input("Informe uma frase: ").lower()

# DEFINA UM CONTADOR PARA CONTAR AS VOGAIS
c = 0

# CRIE UM LAÇO PARA VERIFICAR CADA LETRA DENTRO DA FRASE
for letra in frase:
    # SE LETRA ESTIVER EM VOGAIS
    if letra in vogais:
        # SE FOR VERDADEIRO, INCREMENTE NO CONTADOR
        c += 1
        
# IMPRIMA QUANTAS VOGAIS TEM NA FRASE
print(f"O total de vogais na frase é {c}")