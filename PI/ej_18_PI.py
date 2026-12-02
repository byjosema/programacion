a = int(input("Introduce un número: "))


esPar = lambda x: "es el 0" if x == 0 else "Si" if x % 2 == 0 else "No"

print(esPar(a))

#Preguntar que pasa con el 0