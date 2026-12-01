noites = {
    'pedro': 3,
    'Mari': 3,
    'João': 5,
}
total = 1000

total_noites = sum(noites.values())
print(f'Total de noites: {total_noites}\n')

for nome in noites:
    individual = total * noites[nome] / total_noites
    print(f'{nome}:{' ' * (20 - len(nome))}R$ {individual:.2f}')
print('_'*30)
print(f'{f'R$ {total:.2f}':>30}')