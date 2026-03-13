#Determinar a quantidade de litros de combustível gastos em uma viagem por um automóvel com autonomia de 12 km/litro. 
#Para isso, deverá ser informado o tempo gasto na viagem e a velocidade média do automóvel. Com esses dados será possível calcular a distância percorrida:
#distância = velocidade média * tempo
#e o consumo de combustível usado na viagem:
#consumo = distância / autonomia
#O programa deverá apresentar os seguintes valores: velocidade média, tempo gasto na viagem, distância percorrida e a quantidade de combustível consumido na viagem.

Autonomia = 12
Tempo_viagem = float(input("Digite o tempo gasto na viagem (em horas): "))
Velocidade_media = float(input("Digite a velocidade média do automóvel (em km/h): "))

Distancia = Velocidade_media * Tempo_viagem
Consumo = Distancia / Autonomia

print(f"Velocidade média: {Velocidade_media:.2f} km/h")
print(f"Tempo gasto na viagem: {Tempo_viagem:.2f} horas")
print(f"Distância percorrida: {Distancia:.2f} km")
print(f"Quantidade de combustível consumido na viagem: {Consumo:.2f} litros")