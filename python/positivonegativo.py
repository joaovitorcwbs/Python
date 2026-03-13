#Efetuar a leitura de um valor numérico inteiro positivo ou negativo, a #apresentar o valor lido como sendo positivo. Dica: se o valor lido for menor #que zero, ele deve ser multiplicado por -1.

num = int(input("Digite um valor positivo ou negativo: "))
if (num >= 0):
    print(num)
else:
    num = num * -1
    print(num)

