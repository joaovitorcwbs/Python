#Escreva um programa para ler o nome e a idade de #uma pessoa, e mostre quantos dias de vida ele #possui. Considere sempre anos completos, e que #um ano possui 365 dias.

nome = input("Digite um nome: ")
ano = int(input("Digite uma idade: "))
dias = ano * 365
print(nome)
print(ano)
print("Dias de vida:", dias)