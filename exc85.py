num=[[], []]
valor=0
for c in range(1,9):
    valor=int(input("Digite um numero: "))
    if valor %2==0:
        num[0].append(valor)
    else:
        num[1].append(valor)
num[0].sort()
num[1].sort()
print(f'Você digitou {len(num[0])} e eles foram {num[0]}')
print(f'Você digitou {len(num[1])} e eles foram {num[1]}')
