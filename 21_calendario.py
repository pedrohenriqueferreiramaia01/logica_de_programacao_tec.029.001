import calendar
import os 


os.system("cls")

while True:
    print(" 1 - consulta o calendario")
    print(" 2 - sair do programa")
    opcao = input("informe a opcao desejada: ").strip()
    match opcao:
        case"1":
            ano = int(input("informe o ano: "))
            mes = int(input("informe o nùmero do mês desejado: "))

            os.system("cls")
            if mes <= 12 or mes >= 1:
                print(calendar.month(ano,mes))
            else:
                print("nùmero do mês invàlido: ")
            continue
        case"2":
            break
        
