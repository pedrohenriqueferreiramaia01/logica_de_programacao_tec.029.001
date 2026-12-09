1#tratamento de exceçao
try:
   n1 = int(input('informe um numero inteiro: '))
   print(f' numero informado foi {n1}')
except Exception as e:
  print(f'nao foi possivel verificar o numero. {e}')
