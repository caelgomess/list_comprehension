import os
list_2 = []
list_3 = []
os.system('cls')
usuario = int(input('Digite um número: '))

if usuario % 2 == 0:
    list_2.extend([x for x in range(0, usuario + 1) if x % 2 == 0])
print(f'De 0 à {usuario}, temos {len(list_2)} números pares')
print(list_2)

if usuario % 3 == 0:
    list_3.extend([x for x in range(0, usuario + 1) if x % 3 == 0])
    print(f'De 0 à {usuario}, temos {len(list_3)} números impares')
print(list_3)


    
