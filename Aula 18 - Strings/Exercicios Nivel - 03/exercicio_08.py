# EXERCICIO 08: NORMALIZAÇÃO DE ENTRADA DE TEXTO

# SOLICITE UM NOME E SOBRENOME
nome = input("Informe um nome e sobrenome: ")

# MOSTRE O RESULTADO DE MANEIRA INCORRETA
print(f"A nome informado foi {nome}")

# AGORA ELE SERÁ FORMATADO
nome_f = " ".join(nome.strip().split()).title()

# .STRIP() -> ELIMINA OS ESPAÇOS SOBRANDO DAS PONTAS

# .SPLIT() -> DIVIDE A STRING EM PARTES

# .TITLE() -> DEIXA A PRIMEIRA LETRA DE CADA PLAVRA EM MAIUSCULA

# .JOIN() -> JUNTA OS DOIS ESPAÇOS USANDO (" ")

# IMPRIMA ESTE NOME E SOBRENOME FORMATADO
print(f"Após a formatação o nome formatado ficou: {nome_f}")