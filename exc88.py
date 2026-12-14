from random import randint
lista=list()
jogos=list()
print('Mega sena')
quant=int(input('Quantos jogo você vai comprar'))
tot=1
while tot<=quant:
    cont = 0
    while True:
        num = randint(1, 60)
        if num not in lista:
            lista.append(num)
            cont += 1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    print(lista)
    lista.clear()
    tot+=1


