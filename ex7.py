#Faça um programa que converta uma temperatura em graus Fahrenheit para Celsius. A temperatura em Fahrenheit deverá
#ser lida do teclado. Utilize a fórmula C = (F - 32) * 5/9, onde F é a temperatura em Fahrenheit e C é a temperatura em Celsius.

fahrenheit = float(input("Digite a temperatura em graus Fahrenheit: "))
celsius = (fahrenheit - 32) * 5 / 9
print(f"A temperatura de {fahrenheit:.2f}°F corresponde a {celsius:.2f}°C")