#Faça um programa que leia um número inteiro positivo de três dígitos (de 100 a 999). 
#Gere outro número formado pelos dígitos invertidos do número lido.
#Exemplo: Número lido: 123 Número Gerado:321 

numero = int(input("Digite um número inteiro positivo de três dígitos (de 100 a 999): "))
invertido = (numero % 10) * 100 + ((numero // 10) % 10) * 10 + (numero // 100)
print(f"O número invertido é: {invertido}")

