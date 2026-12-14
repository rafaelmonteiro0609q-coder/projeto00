id=int(input('Digite sua idade: '))
hab=str(input('Tem habilitação? ')). upper()
if hab == 'S':
    hab=True
elif hab == 'N':
    hab =False
if id >= 18 and hab ==True:
    print('Pode dirigir')
else:
    print('Não pode dirigir')
