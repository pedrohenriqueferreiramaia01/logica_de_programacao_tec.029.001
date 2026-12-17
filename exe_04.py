#crie um programa em que o usuario monta lista de nomes de
#pessoas , e o programa exibe a lista em ordem alafabetica.

import os

nomes = []

os.system("cls")
while True:
     print("1 - inserir o nome e exibir lista ")
     print("2 - sair do programa")
     opcao = input("opcao desejado: ").strip()
     os.system("cls")
     match opcao:
        case"1":
         novo_nome = input("informe o novo nome: ").strip().title()
         nomes.sppend(novo_nome)
         os.system("cls")
         print("novo nome cadastrado com sucesso.")
         nomes.sort()
         for nome in nomes:
            print(nome)
         continue
        case"2":
           break
        case _:
             print("opcao invalida")
             continue
