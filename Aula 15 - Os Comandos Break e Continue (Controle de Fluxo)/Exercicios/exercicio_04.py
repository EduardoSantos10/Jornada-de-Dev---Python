# EXERCICIO 04: IGNORAR TENTATIVAS DE MANUTENÇÃO EM MONITORAMENTO

# CRIE O LAÇO PARA PERCORRER DE 1 A 9:
for i in range(1, 9):
    
    # SOLICITE O STATUS AO USUÁRIO
    status = input("Informe um status: ").strip().upper()
    
    # SE O DÍGITO ESTIVER EM "MANUTENÇÃO" 
    if status in {"MANUTENÇÃO", "MANUTENCAO"}:
        continue # AQUI ELE ABORTA A EXECUÇÃO E NÃO IMPRIMI A "PALAVRA"
    
    # AQUI ELE IMPRIMI O STATUS JUNTO DO STATUS
    print(f"O alerta informado no host {i} foi {status}")
    
    # .STRIP() -> AQUI ELE IRÁ REMOVER CARACTERES DO INICIO AO FIM EM PYTHON
    # .UPPER() -> AQUI ELE TRANSFORMARÁ TODAS AS ENTRADAS EM LETRAS MAIÚSCULAS