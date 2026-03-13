#A loja “FiqueFeliz” resolveu liquidar todos os seus produtos, para isso necessita de um programa que ajude calcular os novos preços desses produtos. 
#Elabore um programa que leia o preço de um produto, o valor do desconto (em porcentagem) e calcule o novo preço.
#Imprimir o valor do produto, o desconto e o novo valor.

preco = float(input("Digite o preço do produto: "))
desconto = float(input("Digite o valor do desconto (em porcentagem): "))
novo_preco = preco - (preco * desconto / 100)
print(f"Valor do produto: R$ {preco:.2f}")
print(f"Desconto: {desconto:.2f}%")
print(f"Novo preço: R$ {novo_preco:.2f}")