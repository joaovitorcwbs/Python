#Elabore um programa que leia o tamanho do lado de #um quadrado e informe a área e o perímetro do #quadrado. (Perímetro = 4 * Lado; Área = Lado #elevado ao quadrado

lado = int(input("Digite um tamanho:"))
area = lado ** 2
perimetro = 4 * lado
print("Area =",area)
print("Perimetro =",perimetro)