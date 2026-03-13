#Escrever um programa que faz a leitura de um número inteiro de até 2 dígitos e imprima a soma dos dígitos.
#Considere que somente serão digitados números de 1 ou 2 dígitos

numero = int(input("Digite um número inteiro de até 2 dígitos: "))

soma = (numero // 10) + (numero % 10)
print(f"A soma dos dígitos de {numero} é: {soma}")