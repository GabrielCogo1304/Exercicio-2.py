#Faça um programa para receber um número inteiro representando segundos e imprimir a quantidade correspondente em horas, minutos e segundos
segundos = int(input("Digite um número inteiro representando segundos: "))
horas = segundos // 3600
minutos = (segundos % 3600) // 60
segundos_restantes = (segundos % 3600) % 60
print(f"{horas} horas, {minutos} minutos e {segundos_restantes} segundos")