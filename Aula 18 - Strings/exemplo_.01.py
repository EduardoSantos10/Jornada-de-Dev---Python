# EXEMPLO 01:

# PEÇA O PRIMEIRO NOME
nome = input("Informe o seu nome: ")

# PEÇA O SOBRENOME
ultimo_nome = input("Informe o seu último nome: ")

# MOSTRE O COMPRIMENTO DO NOME
comprimento = len(nome)

# MOSTRE O COMPRIMENTO DO SOBRENONE
compr_ultimo = len(ultimo_nome)

# IMPRIMA OS ENUNCIADOS MOSTRANDO O TAMANHO DE AMBOS
print(f"A quantidade de letras que tem no seu nome é {comprimento}")
print(f"A quantidade de letras que tem no seu último nome é {compr_ultimo}")

# REALIZE A CONCATENAÇÃO COM A ATRIBUIÇÃO DE ESPAÇO (" ")
nome_completo = nome + " " + ultimo_nome

# MOSTRE O NOME COMPLETO
print(f"O nome completo é {nome_completo}")

# VERIFICANDO O TAMANHO DE NOME COMPLETO
tam_nome = len(nome_completo)

# MOSTRE O ENUNCIADO
print(f"A quantidade de letras que compoe o primeiro e último nome é {tam_nome}")