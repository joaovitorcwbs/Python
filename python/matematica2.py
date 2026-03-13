#Ler dois valores reais e a operação matematica (adição, subtração, #multiplicação ou divisão) e mostrar o resultado.

num1 = float(input("Digite o primeiro valor: "))
num2 = float(input("Digite o segundo valor: "))
op = str(input("Digite o operador +, -, *, /: "))
if op == '+':
    resultado = num1 + num2
    print(resultado)
elif op == '-':
    resultado = num1 - num2
    print(resultado)
elif op == '*':
    resultado = num1 * num2
    print(resultado)
elif op == '/':
    resultado = num1 / num2
    print(resultado)
else:
    print("Operação Invalida")
