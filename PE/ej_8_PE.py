numeros = []
CUANTOS = 5
while len(numeros) < CUANTOS:
    try:
        asig = float(input("Introduce un número real: "))
        numeros.append(asig)
        print("Lleva", len(numeros), "numeros")
    except ValueError:
        print("Ha introducido un numero incorrecto.")
    
print("La media es:", sum(numeros)/len(numeros))