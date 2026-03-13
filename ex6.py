#Uma empresa paga a seus empregados um salário de R$1.500,00 por mês mais uma comissão de R$200,00 para cada carro vendido e mais 5% do valor da venda. 
#Construir um programa para calcular o salário do mês de um funcionário, de acordo com o descrito acima. Para o cálculo da comissão e 
#do adicional de 5% do valor da venda, o programa deverá ler o
#número de carros vendidos e valor total das vendas, do empregado, no mês e, imprimir de forma bem explicativa o salário do funcionário:

Salario=1500
comissao=200
Carros_Vendidos=int(input("Digite o número de carros vendidos: "))
Valor_Vendas=float(input("Digite o valor total das vendas: "))

Carros_total=(Valor_Vendas*Carros_vendidos)*0.05
Comissao_total=Carros_Vendidos*comissao
Salario_total=Salario+Comissao_total+Carros_total

print(f"Salário base: R$ {Salario:.2f}")