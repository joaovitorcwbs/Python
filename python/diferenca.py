#Efetuar a leitura de dois valores numéricos inteiros, e apresentar o resultado #da diferença do maior valor pelo menor valor.

valor1 = int(input("Digite o primeiro valor: "))
valor2 = int(input("Digite o segundo valor: "))
if (valor1 >= valor2):
    print(valor1 - valor2)
else:
    print(valor2 - valor1)


