import random
import time

print('Prepare-se...')
time.sleep(random.uniform(2,5))
print('Já!')
inicio = time.perf_counter()
input()

fim = time.perf_counter()
ms = (fim - inicio) * 1000
print(f'{ms:.0f} ms')
