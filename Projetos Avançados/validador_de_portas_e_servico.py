# Crie uma função auditar_portas(portas_abertas, politicas) 
# que receba uma lista de portas abertas em um host e um dicionário mapeando porta: "nome_do_servico".

# 1. Separe as portas em duas listas: conhecidas (presentes em politicas) e desconhecidas (ausentes em politicas).
# 2. Exiba cada porta conhecida acompanhada do respectivo serviço.
print('''
==============================
Validador de portas e serviços
==============================
''')

def auditar_portas(portas_abertas, politicas):
    conhecidas = []
    desconhecidas = []

    for porta in dict.fromkeys(portas_abertas):
        if porta in politicas:
            conhecidas.append((porta, politicas[porta]))
        else:
            desconhecidas.append(porta)

    return conhecidas, desconhecidas

def escrever_resumo(conhecidas, desconhecidas):
    print('Portas conhecidas:')
    for porta, servico in conhecidas:
        print(f'Porta: {porta:>10}  -  Serviço: {servico:>10}')

    print('\nPortas desconhecidas:')
    for porta in desconhecidas:
        print(f'Porta: {porta:>10}  -  Serviço desconhecido')
    print('-' * (42))

conhecido, desconhecido = auditar_portas([22, 80, 443, 8080, 3306, 80], {22: 'SSH', 80: 'HTTP', 443: 'HTTPS', 3306: 'MySQL'})
escrever_resumo(conhecido, desconhecido)