matriz= [[0,0,0],[0,0,0],[0,0,0]]
par=mai=scol=0
for linha in range(0,3):
    for coluna in range(0,3):
        matriz[linha][coluna]=int(input('Digitye um valor: '))

for linha in range(0,3):
    for coluna in range(0,3):
        print(f'[{matriz[linha][coluna]:^5}]',end='')
        if matriz[linha][coluna]%2==0:
            par+=matriz[linha][coluna]
    print()
print(f'A soma dos valores pares é {par}')
for linha in range(0,3):
    scol+=matriz[linha][2]
print(f'A somas dos valores da 3 coluna é {scol}')
for coluna in range(0,3):
    if coluna == 0:
        mai=matriz[1][coluna]
    elif matriz[1][coluna]>mai:
        mai=matriz[1][coluna]
print(f'O maior valor da linha {mai}')