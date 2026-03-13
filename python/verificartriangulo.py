#Ler 3 medidas, e verificar se formam um triângulo. Se formar, verificar qual o #tipo de triângulo formado: Equilátero, Isósceles e Escaleno.

a = float(input("Digite o lado a: "))
b = float(input("Digite o lado b: "))
c = float(input("Digite o lado c: "))
if (a < b + c) and (b < a + c) and (c < a + b):
    if (a == b) and (b == c):
        print("Equilatero")
    elif (a == b) or (a == c) or (b == c):
        print("Isósceles")
    else:
        print("Escaleno")
else:
    print("Medidas não formam um Triângulo")
