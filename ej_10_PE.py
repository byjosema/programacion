numA = int(input("introduce el primer numero: "))

numB = int(input("Introduce el segundo numero:  "))

while numB != 0:
    resto = numA % numB
    numA = numB
    numB = resto
print(numA)