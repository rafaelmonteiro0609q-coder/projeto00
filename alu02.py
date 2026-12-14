bi=50
id=int(input('Digite sua idade'))
aluno=str(input('Você estuda? ')).upper()
if aluno == 'S':
    aluno=True
elif aluno == 'N':
    aluno=False
if id <= 18 and aluno ==True:
    print(f'Você ganhou um desconto de 50% \ne agora seu bilhete esta custando {bi/2}RS')
else:
    print(f'Voce não ganhou o desconto seui bilhete continua {bi}RS')