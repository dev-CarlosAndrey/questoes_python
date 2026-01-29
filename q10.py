valor_casa = float(input("Valor da casa: "))
salario = float(input("Salário: "))
anos = int(input("Anos para pagar: "))

meses = anos * 12
prestacao = valor_casa / meses

if prestacao <= salario * 0.30:
    print("Empréstimo aprovado!")
    print("Valor da prestação mensal: ", prestacao)
else:
    print("Empréstimo negado!")
    print("Prestação mensal: ", prestacao)
