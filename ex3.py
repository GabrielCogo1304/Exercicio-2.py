#Leia um número inteiro qualquer e calcule a soma desse número com os seus três consecutivos (o sucessor, o próximo, e o próximo).
#Construa da maneira mais eficiente possível.

numero = int(input("Digite um número inteiro: "))
soma = numero + (numero + 1) + (numero + 2) + (numero + 3)
print(f"A soma de {numero} com seus três numeros consecultivos é: {soma}")