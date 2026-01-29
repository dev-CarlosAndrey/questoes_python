velocidade = float(input("Velocidade do carro (km/h): "))

if velocidade > 80:
    multa = (velocidade - 80) * 5
    print("Você foi multado!")
    print("Valor da multa: R$", multa)
else:
    print("Velocidade dentro do limite.")
