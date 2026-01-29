preco = float(input("Preço da mercadoria: "))
desconto_percentual = float(input("Percentual de desconto: "))

desconto = preco * desconto_percentual / 100
preco_final = preco - desconto

print("Valor do desconto: ", desconto)
print("Preço a pagar: ", preco_final)
