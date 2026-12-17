# EXERCICIO 10: CONTADOR DE OCORRENCIA DE SUBSTRING

# SOLICITE UMA FRASE
frase = input("Informe uma frase: ").lower()

# SOLICITE UM TRECHO QUE APARECE NO TEXTO
trecho = input("Informe um trecho que aparece na frase: ").lower()

# INICIE O ACUMULADOR EM 0
c = 0

# INCREMENTE NESTE ACUMULADOR, FRASE COM A FUNÇÃO .COUNT(), REALIZANDO A CONTAGEM DE TRECHO
c = frase.count(trecho)

# IMPRIMA QUANTAS VEZES ESTE TRECHO APARECE NA FRASE
print(f"O trecho {trecho} aparece {c} na frase")