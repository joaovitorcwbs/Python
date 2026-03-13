#Ler 3 numeros inteiros e mostrá-los em ordem crescente

a = int(input("Digite primeiro valor: "))
b = int(input("Digite segundo valor: "))
c = int(input("Digite terceiro valor: "))
if (a > b) and (a > c):
    if(b > c):
        print(c, b, a)
    else:
        print(b, c, a)
if (b > c) and (b > a):
    if (c > a):
        print(a, c, b)
if (c > a) and (c > b):
    if (a > b):
        print(b, a, c)
    else:
        print(a, b, c)

