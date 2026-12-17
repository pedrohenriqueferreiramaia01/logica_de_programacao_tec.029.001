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

os.system("cls")
while True:
    nome = input("Informe seu nome: ").strip().title()
    idade = input("informe sua idade: ")
    email = input("Informe seu e-mail: ").strip().lower()
    cpf = input("Informe seu CPF").strip()
    telefone = input("informe seu numero: ")
    os.system("cls")
    
    print(f"Nome: {nome}.")
    print(f"idade:{idade}.")
    print(f"E-mail: {email}.")
    print(f"CPF: {cpf}.")
    print(f"telefone: {telefone}.")

    continuar = input("Inserir dados de outro usuário? [y] para sim ou Enter para encerrar").strip().lower()

    match continuar:
        case "y":
            continue
        case _:
            break