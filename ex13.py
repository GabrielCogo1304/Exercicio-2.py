#Faça um programa para ler as dimensões de um terreno (comprimento c e largura l), bem como o preço do metro de tela p. 
#Imprima o custo para cercar este mesmo terreno com tela.

comprimento = float(input("Digite o comprimento do terreno (em metros): "))
largura = float(input("Digite a largura do terreno (em metros): "))
preço_metro= float(input("Digite o preço do metro de tela: R$ "))

custo= 2 * (comprimento + largura) * preço_metro

print(f"O custo para cercar o terreno é: R$ {custo:.2f}")