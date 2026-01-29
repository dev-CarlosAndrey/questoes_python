salario = float(input("Digite o salário: "))
percentual = float(input("Digite a porcentagem de aumento: "))

aumento = salario * percentual / 100
novo_salario = salario + aumento

print("Valor do aumento: ", aumento)
print("Novo salário: ", novo_salario)
