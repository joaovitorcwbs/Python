# Escrever um programa em Python que leia um termo e mostre o termo escolhido em uma série de Fibonacci 
 
atual = 1 
anterior = 0
cont = 1
termo = int(input("Digite o valor: "))
while cont <= termo:
    print(atual)
    proximo = atual + anterior
    anterior = atual
    atual = proximo
    cont = cont + 1

