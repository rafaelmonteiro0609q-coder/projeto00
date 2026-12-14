import os

restaurante=[{'nome':'Praça', 'categoria':'Japonesa' ,'ativo':False},
                {'nome':'Pizza','categoria':'Pizza','ativo':True,},
                {'nome':'Cantina','categoria':'Italiana','ativo':False}]

def exibir_programa():
    print( """
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
 ╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
 ██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░  
""" )

def exibir_opcoes():
    print('1 cadastrar restaurante')
    print('2 listar restaurante')
    print('3 alternar estado do  restaurante')
    print('4 sair\n')

def finalizar_app():
    exibir_menu('Finalizando...')

def retornar():
    input('\nDigite qualquer tecla para voltar: ')
    main()

def opcao_invalida():
    print('opção invalida\n')
    retornar()

def exibir_menu(texto):
    os.system('cls')
    linha= '*' * len(texto)
    print(linha)
    print(texto)
    print(linha)
    print()

def cadastrar_novo_restaurante():
    exibir_menu('Cadastro de novos restaurantes')
    nome_restaurante=input('Digite o nome do restaurante: ').capitalize()
    categoria=input(f'Digite a categoria do restaurante {nome_restaurante}: ').capitalize()
    dados_restaurante={'nome':nome_restaurante, 'categoria':categoria, 'ativo':False}
    restaurante.append(dados_restaurante)
    print(f'O restaurante \033[33m{nome_restaurante}\033[m foi cadastrado com sucesso!')
    retornar()

def listar_restaurante():
    exibir_menu('Listando restaurantes')

    print(f'{'Nome do restaurante' .ljust(22)} | {' categoria' .ljust(20)} | {' ativo' }')
    for restaurantes in restaurante:
        nome_restaurante=restaurantes['nome']
        categoria=restaurantes['categoria']
        ativo=' ativado' if restaurantes['ativo'] else ' desativado'
        print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')
    retornar()

def alternar_restaurante():
    exibir_menu('Alterando estado do restaurante')
    nome_restaurante=input('Digite o nome do restaurante que deseja alterar o estado: ').capitalize()
    restaurante_encontrado=False

    for restaurantes in restaurante:
        if nome_restaurante == restaurantes['nome']:
            restaurante_encontrado=True
            restaurantes['ativo']= not restaurantes['ativo']

            mensagem=f'O restaurante {nome_restaurante} foi ativado com sucesso'if restaurantes['ativo'] else f'O restaurante {nome_restaurante} foi desativado com sucesso'
            print(mensagem)

    if not restaurante_encontrado:
        print('O restaurante não foi encontrado')
    retornar()

def escolher_opcoes():
    try:
        opcao_escolhida=int(input('Escolha uma das opções: '))
        print(f'\nVocê escolheu a opção {opcao_escolhida}\n')

        if opcao_escolhida ==1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurante()
        elif opcao_escolhida == 3:
            alternar_restaurante()
        elif opcao_escolhida == 4:
            finalizar_app()
        else:
            opcao_invalida()
    except:
        opcao_invalida()


def main():
    os.system('cls')
    exibir_programa()
    exibir_opcoes()
    escolher_opcoes()

if __name__=='__main__':
    main()

