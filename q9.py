while True:
    print("\n--- CALCULADORA ---")
    print("Escolha uma operação:")
    print("+  Soma")
    print("-  Subtração")
    print("*  Multiplicação")
    print("/  Divisão")
    print("0  Sair")

    operacao = input("Digite a operação desejada: ")

    if operacao == "0":
        print("Saindo da calculadora...")
        break

    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    if operacao == "+":
        print("Resultado:", num1 + num2)

    elif operacao == "-":
        print("Resultado:", num1 - num2)

    elif operacao == "*":
        print("Resultado:", num1 * num2)

    elif operacao == "/":
        if num2 != 0:
            print("Resultado:", num1 / num2)
        else:
            print("Erro: divisão por zero!")

    else:
        print("Operação inválida!")
