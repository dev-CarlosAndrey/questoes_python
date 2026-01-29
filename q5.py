km = float(input("Quantidade de km percorridos: "))
dias = int(input("Quantidade de dias alugados: "))

preco = (dias * 60) + (km * 0.15)
print("Preço a pagar: R$", preco)
