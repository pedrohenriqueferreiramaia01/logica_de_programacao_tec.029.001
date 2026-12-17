import os


usuario = {}

os.system("cls")
usuario['nome'] = input("informe o nome: ").strip().title()
usuario['idade'] = int(input("informe seua idade: "))
usuario['email'] = input("informe seu email: ").strip().title()
usuario['cpf'] = input("informe seu cpf: ").strip()
usuario['telefone'] = input("informe o telefone: ").strip()

#exibi os dados via loop
for chave, valor in usuario.items():
    print(f"{chave.capitalize()}: {valor}")