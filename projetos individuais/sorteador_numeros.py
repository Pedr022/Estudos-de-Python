lista = []

def sortear(inicio, fim):
    import random
    return random.randint(inicio, fim)

def sorteador():
    global lista
    
    for e in range(15):
        numero = sortear(1,25)

        while True:
            if numero in lista:
                numero = sortear(1,25)
            else:
                break

        lista.append(numero)
        return

sorteador()
lista.sort()

for num in lista:
    print(f'|{num}', end='', flush=True)
print('|')

