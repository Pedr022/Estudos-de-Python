lista = []

def sortear(inicio, fim):
    import random
    return random.randint(inicio, fim)

def sorteador(total_jogos, qntd_chutes):
    global lista
    
    for e in range(qntd_chutes):
        numero = sortear(1,total_jogos)

        while True:
            if numero in lista:
                numero = sortear(1,total_jogos)
            else:
                break

        lista.append(numero)
    return

sorteador(25, 15)
lista.sort()

for num in lista:
    print(f'|{num}', end='', flush=True)
print('|')

