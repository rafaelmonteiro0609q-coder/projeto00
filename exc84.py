temp=[]
princ=[]
l=0
p=0

while True:
    temp.append(str(input(' Nome: ')))
    temp.append(float(input('Peso: ')))
    if len(princ)==0:
        p=l=temp[1]
    else:
        if temp[1]>p:
            p=temp[1]
        if temp[1]<l:
            l=temp[1]


    princ.append(temp[:])
    temp.clear()

    resp=str(input('Quer contiunuar S/N')).upper()
    if resp in 'Nn':
        break
    while resp not in 'SN':
        print('ERRADO')
        resp = str(input('Quer contiunuar S/N')).upper()

print(princ)
print(f'Ao todo {len(princ)} pessoas se cadastraram')
print(f'O maior peso foi de {p}KG')
for pessoa in princ:
    if pessoa[1]==p:
        print(pessoa[0])
print(f'O menor peso foi de {l}KG')