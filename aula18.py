'''teste=list()
teste.append('Gustavo')
teste.append(40)
galera=list()
galera.append(teste[:])
teste[0]='Maria'
teste[1]=22
galera.append(teste[:])
print(galera)'''
'''galera=[['Joao', 19],['Ana', 33],['Joaquim', 13],['Maria', 45]]
for p in galera:
    print(f'{p[0]} tem {p[1]} anos')'''
galera=list()
dado=list()
for c in range(0,5):
    dado.append(str(input('Nome: ')))
    dado.append(int(input('Idade: ')))
    galera.append(dado[:])
    dado.clear()
print(galera)
for p in galera:
    if p[1] >=18:
        print(f'{p[0]} é maior de idade pois tem {p[1]} anos')
    else:
        falta=18-p[1]
        print(f'{p[0]} nao é maior de idade pois tem {p[1]} anos,\nfalta {falta} anos parea ela chegar nos 18 anos')

