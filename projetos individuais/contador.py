def contador(lista_numeros):
    impar = 0
    par = 0
    for num in lista_numeros:
        if num % 2 != 0:
            impar += 1
        else:
            par += 1
    return impar, par

nimpar, npar = contador([2,3,5,7,8,11,12,13,16,18,19,21,22,24,25])
nimpar2, npar2 = contador([1,3,4,7,9,10,12,14,15,17,19,21,22,24,25])
print(f'Ímpares: {nimpar}\nPares: {npar}')
print(f'Ímpares: {nimpar2}\nPares: {npar2}')