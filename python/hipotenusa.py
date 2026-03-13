#Escreva um programa que leia os valores dos catetos de um triângulo retângulo #e que ao final apresente o valor da hipotenusa.

cateto1 = float(input("Digite o valor do primeiro cateto: "))
cateto2 = float(input("Digite o valor do segundo cateto: "))
hipotenusa = (cateto1 ** 2 + cateto2 ** 2)**0.5

print(hipotenusa)
