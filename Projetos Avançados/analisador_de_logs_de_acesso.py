# Dado um conjunto de linhas de log no formato ["IP - STATUS - TEMPO_MS"], escreva uma função que:
# 1. Conte quantas requisições cada endereço IP realizou.
# 2. Identifique o maior tempo de resposta (TEMPO_MS) registrado para requisições com status 200.
# 3. Retorne um resumo ordenado pelos IPs com mais acessos.

print('''
============================
Analisador de logs de acesso
============================
''')

logs = [
    # IP - STATUS - TEMPO_MS
    "192.168.1.10 - 200 - 45",
    "10.0.0.5 - 403 - 12",
    "192.168.1.10 - 200 - 120",
    "172.16.0.2 - 500 - 310",
    "10.0.0.5 - 200 - 88",
]

def count_request(list_logs):
    from collections import Counter

    return Counter(e.split(' - ')[0] for e in list_logs)

def count_status(list_logs):
    count_status_200 = []

    for e in list_logs:
        if e.split(' - ')[1] == '200':
            count_status_200.append(float(e.split(' - ')[2]))

    return max(count_status_200)

def analyze_logs(list_logs):
    n_request = dict(count_request(list_logs))
    max_time = count_status(list_logs)

    for ip in n_request:
        print(f'ip: {ip:>15}   -   requesições: {n_request[ip]}')

    print(f'\nMaior tempo de resposta do servidor com status 200: {max_time:.0f} ms')
    print('-' * (55 + int(len(list(f'{max_time:.0f}')))))

    return n_request

analyze_logs(logs)