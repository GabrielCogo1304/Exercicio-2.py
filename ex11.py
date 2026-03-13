#Receba a altura do degrau de uma escada 
# e a altura que o usuário deseja alcançar subindo a escada. 
# Calcule e mostre quantos degraus o usuário deverá subir para atingir seu objetivo.

altura_degrau = float(input("Digite a altura do degrau da escada (em metros): "))
altura_desejada = float(input("Digite a altura que deseja alcançar subindo a escada : "))

print(f"Para alcançar a altura de {altura_desejada} metros, você deverá subir {altura_desejada / altura_degrau:.0f} degraus, concluindo o objetivo")