try:
    nome = input("informe seu nome: ").strip().title()
    idade = int(input("informe sua idade: "))
    altura = float(input("informe sua altura: "))

    print(f"nome: {nome}")
    print(f"idade: {idade}")
    print(f"altura:{altura}")
except Exception as e:
    print(f"nao foi possivel verificar as informacoes. {e}. ")
