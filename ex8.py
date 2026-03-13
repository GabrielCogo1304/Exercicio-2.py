#Faça um programa que:
#- Leia a cotação do dólar
#- Leia um valor em dólares
#- Converta esse valor para Real (consulte a cotação atual do dólar na Internet)
#- Mostre o resultado

cotação = float(input("Digite a cotação do dólar: "))
valor = float(input("Digite um valor em dólares: "))

Real= valor * cotação
print(f"O valor de {valor:.2f} dólares vira R$ {Real:.2f} reais")
