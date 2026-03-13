#Escreva um programa que gere a série de Fibonacci até o vigésimo termo.

atual = 1
anterior = 0
cont = 1
while cont <= 20:
    print(atual)
    proximo = atual + anterior
    anterior = atual
    atual = proximo
    cont = cont + 1

