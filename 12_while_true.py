1#laco de repeticao
while True:
    print('1 - calcular media do aluno')
    print('2 - sair do -programa')
    opcao = input('opcao desejada: ').strip()
    
    match opcao:
        case'1':
            aluno = input(('informe o nome do aluno: ').strip().title())
            nota1 = int(input('informe a 1 nota: '))
            nota2 = int(input('informe a 2 nota: '))
            media = (nota1 + nota2)/2

            print(f'media de {aluno} e {media:.2f}')

            if media >=7:
                print(f'{aluno} esta aprovado. ')
            else:
                print(f' {aluno} esta reprovado. ')
            continue
        case '2':
            print('programa encerrado. ')
            break
        case _:
            print('opcao invalida. ')
            continue
