# Escreva uma função que leia um texto multi-linha no formato CHAVE=VALOR, ignorando linhas vazias ou comentários iniciados por #:
# 1. Converta valores numéricos inteiros para int e booleanos (true/false, sem distinção de maiúsculas/minúsculas) para bool.
# 2. Levante ou registre um aviso claro caso encontre uma linha sem o separador =.

print('''
==============================
parser de configuração simples
==============================
''')

def leitorTexto(texto):
    lista_texto = texto.split('\n')
    lista_conteudo = []

    for x, lin in enumerate(lista_texto):
        lin = lin.strip()

        if lin == '' or lin.startswith('#'):
            continue

        try:
            chave, valor = lin.split('=',1)
            chave, valor = chave.strip(), valor.strip()
        except ValueError:
            print(f'Erro, linha sem separador, linha: {x+1}')
            continue

        if valor.isdigit():
            valor = int(valor)
        elif valor.lower() == 'true':
            valor = True
        elif valor.lower() == 'false':
            valor = False

        lista_conteudo.append((chave,valor))

    return lista_conteudo

texto = '''valor = 3 
resultado=4
61
      
ola=3
oioioi
value=truE
falsificado=FALSE
olaolaola=True
#coment
vinte=42.7=2
#comentario'''

print(leitorTexto(texto))
