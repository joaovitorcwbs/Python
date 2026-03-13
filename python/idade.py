#Faça um programa que receba o ano de nascimento de uma pessoa e o ano atual. #Calcule e mostre:A idade dessa pessoa;Quantos anos ele terá em 2028.

anodenascimento = int(input("Digite o ano de nascimento: "))
anoatual = int(input("Digite o ano atual: "))
idade = anoatual - anodenascimento
idadeem2028 = 2028 - anodenascimento

print("Idade:", idade)
print("Idade em 2028:", idadeem2028)

