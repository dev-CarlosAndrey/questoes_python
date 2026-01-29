cigarros_dia = int(input("Cigarros fumados por dia: "))
anos_fumando = int(input("Anos fumando: "))

total_cigarros = cigarros_dia * 365 * anos_fumando
minutos_perdidos = total_cigarros * 10
dias_perdidos = minutos_perdidos / 1440

print("Dias de vida perdidos: ", dias_perdidos)
