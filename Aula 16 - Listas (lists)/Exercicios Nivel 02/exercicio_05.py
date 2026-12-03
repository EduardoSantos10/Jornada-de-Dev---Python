# EXERCICIO 05: REMOVENDO UM ELEMENTO

# CRIE UMA LISTA COM STRINGS
linguagens = ["python", "java", "c", "c++", "sql"]

# SE "c" ESTIVER EM LINGUAGENS
if "c" in linguagens:
    # REMOVA O CARACTERE "c"
    linguagens.remove("c")
    
    # EMITA A MENSAGEM QUE O CARACTERE FOI REMOVIDO
    print("Caractere removido!")
    
else: # SENÃO:
    
    # PRINTE A MENSAGEM QUE NÃO FOI ENCONTRADO
    print("Elemento não foi encontrado!")
    
# IMPRIMA A LISTA ATUALIZADA
print(f"A lista atualizada é: {linguagens}")