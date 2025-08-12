import functions

print('MENU - LISTA DE TAREFAS')
print('------')

while True:
    print('Escolha a opção que deseja\n1-Adcionar Tarefa\n2-Concluir Tarefa\n3-Listar Tarefas\n4-Sair')
    try:
        opcao = int(input('Opção Escolhida: '))
    except ValueError:
        print('**Escolha uma das opções disponiveis!')
        continue
    if opcao == 1:
        functions.adicionar_tarefa()

    elif opcao == 2:
        functions.concluir_tarefa()

    elif opcao == 3:
        functions.listar_tarefas()

    elif opcao == 4:
        print('Saindo! Até mais...')
        break
    else:
        print('**Escolha uma das opções disponiveis!')