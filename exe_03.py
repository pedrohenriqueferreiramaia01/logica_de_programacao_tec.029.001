#todo: exe_03.py
#crie um prograsma para um cinema, onde o usuario informa o nome 
#e a idade, e em seguida, limpa o terminal e exibe uma lista de 
# 5 filmes, suas respestivas salas do filme desejado, e o programa  
#devera imprimer o ingresso e encerrar, caso o usuario tenha a 
#idade minima para ver o filme . senao, o programa deve bloquear 
#a entrada do usuario e re-exibeir o menu para que o mesmo possa 
#escolher outro filme 

#importa biblioteca 

import os 

os.system('cls')

#entrada de dados 
nome = input('informe seu nome: ').strip().title()
idade = int(input("informe sua idade "))
idade_minima = 0
filme = None

os.system('cls')

#lista de 5 filmes 
while True:
 print('sala 1 - homem aranha - livre')
 print('sala 2 - coringa -18 anos')
 print('sala 3 - vingadores - 12 anos')
 print('sala 4 - branca de neve - 10 anos')
 print('sala 5 - panico 16 anos')
 sala = input('informe a sala: ').strip()
 os.system('cls')
 match sala:
  case"1":
   filme = "homem aranha"
   idade_minima = 0
  case"2":
   fime = "coringa"
   idade_minima = 16
  case"3":
   filme = "vingadores"
   idade_minima = 12 
  case"4":
   filme = "branca de neve"
   idade_minima = 10
  case"5":
   filme = "panico"
   idade_minima = 16
  case _:
   print("sala inexistente")
   continue
   
 if idade >= idade_minima:
  print(f"ingresso para {filme} liberado para {nome} .0")
  print("tenha um bom filme: ")
  break
 else:
  print(f"ingresso para {filme} proibido para {nome}.")
  print("favor esquelher outro filme. ")
  continue
 




