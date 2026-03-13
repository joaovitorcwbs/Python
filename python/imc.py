#O IMC - Indice de massa comporal é um criterio da Orgazição Mundial de Saúde #para dar uma indicação sobre a condição de peso de uma pessoa adulta. A #formula é IMC = peso / (altura)². Elabore um pogra, a que leia o peso e a #altura de um adulto e mostre sua condição.
#    IMC em adultos              Condição
#    abaixo de 18,5             abaixo do peso
#    entre 18,5 e 25            peso normal
#    entre 25 e 30              acima do peso
#    acima de 30                obeso

peso = float(input("Digite o peso: "))
altura = float(input("Digite a altura: "))
imc = peso / (altura ** 2)
print ("IMC = ", imc)
if (imc <= 18.5):
    print("Abaixo do peso")
elif (imc > 18.5) and (imc <= 25):
    print("Peso normal")
elif (imc > 25) and (imc <= 30):
    print("Acima do peso")
else:
    print("Obeso")
