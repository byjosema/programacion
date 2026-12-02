a = int(input("Introduce un número: "))

b = int(input("Introduce otro número: "))

sonIguales = lambda x, y: "Si" if x == y else "No"

print(sonIguales(a,b))