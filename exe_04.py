#crie um programa em que o usuario monta lista de nomes de
#pessoas , e o programa exibe a lista em ordem alafabetica.

import os

nomes = []

os.system("cls")
while True:
    while True:
     print("1 - inserir o nome")
     print("2 - exibir lista")
     print("3 - sair do programa")
     opcao = input("opcao desejado: ").strip()
     os.system("cls")
     match opcao:
        case"1":
            nome = input("informe o novo nome: ").strip().title()

            #insere novo nome na lista
            nomes.append(nome)


            os.system("cls")
            print("nome cadastrado com sucesso!")
            continue
        case"2":
            for i,nome in enumerate(nomes, start=1):
                print(f"{i} nome: {nome}")
        case "4":
            nomes.sort()
            for nome in nomes:
                print(nome)
        case"5":
             break
        case _:
             print("opcao invalida")
             continue
