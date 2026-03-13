#Leia o código de um determinado produto e mostre a sua classificação:
#Código         Classificação
# 1             Alimento não perecível
# 2, 3 ou 4     Alimeto perecível
#5 ou 6         Vestuário
# 7             Higiene pessoal
#8 até 15       Limpeza
# Outro código  Inválido

cod = int(input("Digite o código do produto: "))
if (cod == 1):
    print("Alimento não perecível")
elif (cod == 2) or (cod == 3) or (cod == 4):
    print("Alimento perecível")
elif (cod == 5) or (cod == 6):
    print("Vestuário")
elif (cod == 7):
    print("Higiene pessoal")
elif (cod >= 8) and (cod <= 15):
    print("Limpeza")
else:
    print("Código inválido")
 
