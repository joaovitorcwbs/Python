#Escreva um programa que calcule o que deve ser pago por um produto, #considerando o preço normal da etiqueta e a escolha da condição de pagamento, #segunda a tabela abaixo:
#   Código      Condição de Pagamento
#   1           á vista, 10% de desconto
#   2           á vista no credito, 5% de desconto
#   3           Em duas vezes sem juros
#   4           Em três vezes com juros de 10%

preco = float(input("Digite o preço: "))
cod = int(input("Digite o código: "))
if (cod == 1):
    novopreco + preco * 0.90
    print("Preço a vista com desconto: ", novopreco)
elif (cod == 2):
    novopreco = preco * 0.95
    print("Preço a vista no credito: "< novopreco)
elif (cod == 3):
    novopreco = preco / 2
    print("Duas parcelas de = ", novopreco)
elif (cod == 4):
    novoreco("Três parcelas de = ", novopreco)
else:
    print("Código inexistente!")
