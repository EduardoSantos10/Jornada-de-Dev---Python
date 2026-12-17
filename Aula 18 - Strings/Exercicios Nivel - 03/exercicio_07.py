# EXERCICIO 07: BUSCA DE CARACTERE COM FLAG E BREAK

# INFORME UMA PALAVRA
plv = input("Informe uma palavra: ").lower()

# INFORME UMA LETRA
ltr = input("Informe uma letra: ").lower()

# INICIE A FLAG EM FALSE
encontrada = False

# INICIE O LAÇO PARA PERCORRER I EM PLV:
for i in plv:
    # SE PLV FOR IGUAL A LTR
    if i == ltr:
        # A FLAG MUDA P/ TRUE
        encontrada = True
        # NESTE MOMENTO O LAÇO PARA
        break

# SE ENCONTRADA
if encontrada:
    # IMPRIMA A MENSAGEM QUE ENCONTROU A LETRA
    print(f"Letra {ltr} encontrada!")
# SE NÃO
else:
    # IMPRIMA QUE ELA NÃO FOI ENCONTRADA
    print("Letra não encontrada...")