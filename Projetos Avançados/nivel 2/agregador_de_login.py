# Agregador de Tentativas de Login (Casos de Borda + set / Counter)
# Dado um conjunto de registros no formato "usuario;ip;sucesso" (onde sucesso é "true" ou "false"), 
# escreva uma função que processe os dados ignorando linhas vazias ou malformadas (sem exatamente 3 campos):

# Retorne, de forma estruturada (sem depender de print dentro da função de cálculo):
# 1. Um dicionário ou lista ordenada com a quantidade de falhas por usuario.
# 2. Um conjunto (set) com os ips que tiveram pelo menos uma falha, mas nenhum sucesso (retorne set() vazio se não houver nenhum).
# Garanta que entradas com espaços em volta dos campos (ex.: " admin ; 10.0.0.1 ; FALSE ") sejam tratadas corretamente.
# Conjunto de registros de exemplo:

print('''
===============================
Agregador de tentativas e login
===============================
''')

from collections import Counter
import re

def contador_falses(lista_registros):
    try:
        contagem = [e[1:3] for e in lista_registros if e[-1].lower() == 'false']
        contagem_falses = Counter([e[0] for e in contagem]).most_common()

        return contagem_falses
    except:
        print('Lista de registros está com valores incorretos!')
        return None

def count_falhas_sem_sucesso(lista_registros, lista_falhas):
    cont_falhas_sem_sucesso = []
    
    for IP in dict.fromkeys(lista_falhas):
        verificador = True

        for reg in lista_registros:
            if IP[0] == reg[1]:
                if reg[2].lower() == 'true':
                    verificador = False
                    break
        
        if verificador:
            cont_falhas_sem_sucesso.append(IP[0])

    return cont_falhas_sem_sucesso

def processa_dados(registros):
    lista_valores = []
    for lin in registros:
        lin = lin.strip()

        if lin == '':
            continue

        try:
            campos = lin.split(';')
            if len(campos) != 3:
                continue

            usuario, ip, sucesso = (valor.strip() for valor in campos)
            sucesso = ''.join(re.findall(r'[a-zA-Z]', sucesso))
        except ValueError:
            continue

        if not re.findall(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b", ip):
            continue
        if sucesso.lower() != 'false' and sucesso.lower() != 'true':
            continue

        lista_valores.append((usuario, ip, sucesso))

    contagem = contador_falses(lista_valores)
    cont_falhas_sem_sucesso = count_falhas_sem_sucesso(lista_valores, contagem)

    return dict(contagem), set(cont_falhas_sem_sucesso)

if __name__ == '__main__':
    registros = [
		"admin;10.0.0.1;false",
	"admin;10.0.0.2;true",
	" admin ; 10.0.0.5 ; FALSE ",
	"usuario1;10.0.0.3;false",

	"usuario2;10.0.0.1;true",
	"usuario2;10.0.0.4;false",
	"usuario3;10.0.0.6;true",
	"usuario3;10.0.0.7;TRUE",
	"usuario4;10.0.0.8;false",
	"usuario4;10.0.0.9;false",
    "admin;10.0.0.1;false",
    "usuario1;10.0.0.3;false",
    "usuario2;10.0.0.4;false",
    "usuario4;10.0.0.8;false",
	"usuario5;10.0.0.10",
	"linha;com;campos;extras",
    ";",
	"",
    "   ",
    ]

    num_falhas, num_falhas_sem_sucesso = processa_dados(registros)

    print('Número de falhas por usuário:\n+'+'-'*52, end='+\n')
    for e in num_falhas:
        print(f'| ip: {e:>15}  -  quantidade de falhas: {num_falhas[e]:>4}', end=' |\n')
    print('+'+'-'*52, end='+\n')

    print('\nips sem sucesso:\n+'+'-'*21, end='+\n')
    for e in num_falhas_sem_sucesso:
        print(f'| ip: {e:>15}', end=' |\n')
    print('+'+'-'*21, end='+\n')
