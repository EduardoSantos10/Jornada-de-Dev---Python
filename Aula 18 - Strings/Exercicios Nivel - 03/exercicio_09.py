# EXERCICIO 09: VERIFICADOR DE PALÍNDROMO

# SOLICITE UMA PALAVRA
plv = input("Informe uma palavra: ").strip().lower()

# CRIE A VAR "INVERTIDA" PARA RECEBER A PALAVRA INVERTIDA
invertida = plv[::-1]

# SE PLV FOR IGUAL A INVERTIDA
if plv == invertida:
    # ELA É PALÍNDROMO
    print("É palíndromo")
    # SE NÃO
else:
    # ELA NÃO É PALÍNDROMO
    print("Não é palíndromo")