# Dada uma lista de tuplas representando (preco_unitario, quantidade_vendida) de um produto em diferentes cenários de preço:
# 1. Calcule a receita total em cada cenário.
# 2. Identifique qual variação de preço gerou a maior receita bruta e qual foi a diferença percentual em relação ao cenário anterior.

print('''
=====================================
Simulador de orçamento e elasticidade
=====================================
''')

def calcular_receita_total(cenarios):
    receita = []

    for e in cenarios:
        preco, quantidade = e
        receita_cenario = preco * quantidade
        receita.append((preco, quantidade, receita_cenario))
    return receita

def identificar_maior_cenario(cenarios):
    if not cenarios:
        return None, None
    
    maior_receita = float('-inf')
    maior_cenario = None
    diferenca_percentual = None

    for i, (preco, quantidade, receita_cenario) in enumerate(cenarios):
        if receita_cenario > maior_receita:
            maior_receita = receita_cenario
            maior_cenario = (preco, quantidade, receita_cenario)

            if i == 0:
                diferenca_percentual = None
            else:
                receita_anterior = cenarios[i - 1][2]
                if receita_anterior != 0:
                    diferenca_percentual = ((receita_cenario - receita_anterior) / receita_anterior) * 100
                else:
                    diferenca_percentual = None

    return maior_cenario, diferenca_percentual

receita_por_cenario = calcular_receita_total([
    (10, 100), (12, 90), (15, 80), (20, 70),
    (8, 120), (9, 110), (11, 95), (13, 85),
    (16, 75), (18, 72), (22, 65), (25, 55)
])

print('Receita por cenário:')
for preco, quantidade, cenario in receita_por_cenario:
    print(f'Preço: R$ {f"{preco:.2f}":>7}  -  Quantidade: {quantidade:>5}  -  Receita do cenário: R$ {f"{cenario:.2f}":>10}')

print('\nMaior cenário de receita:')
maior_cenario, diferenca_percentual = identificar_maior_cenario(receita_por_cenario)

print(f'Preço: R$ {maior_cenario[0]:.2f}\nQuantidade: {maior_cenario[1]}\nReceita do cenário: R$ {maior_cenario[2]:.2f}')
print(f'\nDiferença percentual em relação ao cenário anterior: {diferenca_percentual:.2f}%')
print('-' * (54 + len(list(f'{diferenca_percentual:.2f}'))))
