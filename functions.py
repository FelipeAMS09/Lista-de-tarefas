ARQUIVO = 'arquivo.txt'

tarefas = []

try:
    with open(ARQUIVO, 'r', encoding='utf-8') as file:
        for linha in file:
            tarefas.append(linha.strip())
except FileNotFoundError:
    pass

def adicionar_tarefa():
    tarefa = input('Digite a Tarefa: ').title()
    if tarefa in tarefas:
        print('Tarefa já consta na Lista de Tarefas!')
    else:
        tarefas.append(tarefa)
        with open(ARQUIVO, 'a', encoding='utf-8') as file:
            file.write(tarefa + '\n')

def concluir_tarefa():
    tarefa = input('Digite a Tarefa à ser Removida: ').title()
    if tarefa not in tarefas:
        print('Tarefa não está na Lista de Tarefas!')
    else:
        tarefas.remove(tarefa)
        with open(ARQUIVO, 'w', encoding='utf-8') as file:
            for tarefa in tarefas:
                file.write(tarefa + '\n')
        print('Tarefa Removida!')

def listar_tarefas():
    print('MENU - LISTA DE TAREFAS')
    print('------')
    with open(ARQUIVO, 'r', encoding='utf-8') as file:
        for indice, linha in enumerate(file):
            print(f'{indice + 1} - {linha.strip()}')
            
        
