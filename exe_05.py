#crie um programa  em que o usuario possa cadastrar quantos
#usuario quiser, com os seguintes dados:
#nome
#idade
#e-mail
#cpf
#telefone 
#ao final o programa exibe a lista co, os dados dos usuario 
# #cadastrados.


import os


usuario = {}

os.system("cls")
while True:
    print("1 - exibir o nome e exibir na lista")
    print("2 - sair do programa")
    opcao = input("opcao desejada: ").strip()
    os.system("cls")
    match opcao:
        case"1":
            usuario['nome'] = input("informe o nome: ").strip().title()
            usuario['idade'] = int(input("informe seua idade: "))
            usuario['email'] = input("informe seu email: ").strip().title()
            usuario['cpf'] = input("informe seu cpf: ").strip()
            usuario['telefone'] = input("informe o telefone: ").strip()

            #exibi os dados via loop
            for chave, valor in usuario.items():
                print(f"{chave.capitalize()}: {valor}")
                continue
        case"2":
            break
        case _:
            print("opcao invalida")
            continue

