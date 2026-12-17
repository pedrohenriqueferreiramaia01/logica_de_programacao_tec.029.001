import os


#lista de dicionario
usuarios = (
  
{   'nome': "fulano"
    'idade': 18 
},
{
    'nome': "ciclano"
    'idade': 25 }

{ 'nome':"beltrano"
    'idade': 3 }
)

os.system("cls")
for usuario in usuarios:
    for chave, valor in usuario.items():
        print(f"{chave.capitalize()}: {valor}")
        print(f"\n('-'"*40)/n")