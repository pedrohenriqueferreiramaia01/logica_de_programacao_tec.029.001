while True:
    print("1 - calcular imc")
    print("2 - sair do programa")
    try:
        opcao = input("opcao desejada: ")

        match opcao:
            case"1":
                nome = input("informe seu nome: ").strip().title()
                massa = float(input("informe sua massa em kg: "))
                altura = float(input("onforme sua altura em metros: "))
                imc = massa/(altura**2)

                print(f"valor do imc de {nome} e {imc:.2f}")
                continue
            case"2":
              break 
            case _:
                    print("opcao invalidda")
                    continue
    except Exception as e:
                    print(f"nao foi possivel calcular o imc. {e}.")
    