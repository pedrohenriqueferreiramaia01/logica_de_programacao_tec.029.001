x = float(input("informe o valor de x: ").replace(",","."))
y = float(input("informe o valor de y: ").replace(",","."))

#menu
print("1 - soma")
print("2 - subtração")
print("3 - multiplicação")
print("4 - divisão")
opção = input("opção desejada: ").strip()

match opção:
    case "1":
        print(f"a soma dos numeros e {x+y}")
    case "2":
        print(f"a subtracoa dos numeros e {x-y}")
    case "3":
        print(f"a multiplicacao dos numeros e {x*y}")
    case "4":
        print(f"a divisao dos numeros e {x/y}")
    case _:
        print("opção invalida")