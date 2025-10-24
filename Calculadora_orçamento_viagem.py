destino = input('Qual é o destino da viagem? ')
distancia = float(input('Qual é a distância até o destino (km)? '))
preco_litro = float(input('Qual é o preço do combustível por litro (€)? '))
consumo = float(input('Qual é o consumo médio do carro (litros por 100 km)? '))
dias = int(input('Quantos dias de estadia? '))
preco_diario = float(input('Qual é o custo diário do hotel (€)? '))

custo_combustivel = (distancia / 100) * consumo * preco_litro
custo_hotel = dias * preco_diario
total = custo_combustivel + custo_hotel

print('\nDestino:', destino)
print('Distância:', distancia, 'km')
print('Custo com combustível:', round(custo_combustivel, 2), '€')
print('Custo com hotel:', round(custo_hotel, 2), '€')
print('Custo total da viagem:', round(total, 2), '€')
