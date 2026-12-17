import os


#declaraçao do dicionario
usuario = {
     'nome':"alex machado",
     'idade': 41,
     'email':"alex@gmail.com",
     'cpf':"123456789-12"
}

os.system("cls")

#exibi dado por dado
print(f"nome: {usuario.get('nome')}")
print(f"idade: {usuario.get('idade')} anos")
print(f"email: {usuario.get('email')}")
print(f"cpf: {usuario.get('cpf')}")
