OPCOES = {'1': 'Ótimo',
          '2': 'Bom',
          '3': 'Regular',
          '4': 'Péssimo'}


def ler_avaliacoes():
    avaliacoes = []
    try:
        with open('avaliacoes.txt', 'r', encoding='utf-8') as arquivo:
            for linha in arquivo:
                idade, avaliacao = linha.strip().split(';')
                avaliacoes.append((int(idade), avaliacao))
    except FileNotFoundError:
        pass
    return avaliacoes


def cadastrar_avaliacao():
    while True:
        try:
            idade = int(input('Idade do cliente: '))
            if 0 <= idade <= 120:
                break
        except ValueError:
            pass
        print('Digite uma idade válida entre 0 e 120.')

    print('1. Ótimo\n2. Bom\n3. Regular\n4. Péssimo')
    while True:
        opcao = input('Avaliação do atendimento: ')
        if opcao in OPCOES:
            break
        print('Escolha uma opção de 1 a 4.')

    with open('avaliacoes.txt', 'a', encoding='utf-8') as arquivo:
        arquivo.write(f'{idade};{OPCOES[opcao]}\n')
    print('Avaliação cadastrada!')


def listar_avaliacoes():
    avaliacoes = ler_avaliacoes()
    print('\n===== AVALIAÇÕES CADASTRADAS =====')
    if not avaliacoes:
        print('Nenhuma avaliação cadastrada.')
        return
    for numero, (idade, avaliacao) in enumerate(avaliacoes, 1):
        print(f'Cliente {numero} - Idade: {idade} - Avaliação: {avaliacao}')


def consultar_estatisticas():
    avaliacoes = ler_avaliacoes()
    print('\n===== ESTATÍSTICAS DAS AVALIAÇÕES =====')
    if not avaliacoes:
        print('Nenhuma avaliação cadastrada.')
        return
    print(f'Total de respondentes: {len(avaliacoes)}')
    for tipo in OPCOES.values():
        quantidade = sum(1 for _, avaliacao in avaliacoes if avaliacao == tipo)
        print(f'{tipo}: {quantidade}')
    mais_velho = max(avaliacoes, key=lambda cliente: cliente[0])
    mais_novo = min(avaliacoes, key=lambda cliente: cliente[0])
    print(f'Respondente mais velho:\nIdade: {mais_velho[0]} anos\nAvaliação: {mais_velho[1]}')
    print(f'Respondente mais novo:\nIdade: {mais_novo[0]} anos\nAvaliação: {mais_novo[1]}')


def main():
    while True:
        print('\n===== SISTEMA DE AVALIAÇÃO DO CINEMA =====')
        print('1. Cadastrar avaliação')
        print('2. Listar avaliações')
        print('3. Consultar estatísticas')
        print('4. Sair')
        opcao = input('Escolha uma opção: ')
        if opcao == '1':
            cadastrar_avaliacao()
        elif opcao == '2':
            listar_avaliacoes()
        elif opcao == '3':
            consultar_estatisticas()
        elif opcao == '4':
            print('Você saiu do programa.')
            break
        else:
            print('Opção inválida.')


if __name__ == '__main__':
    main()
