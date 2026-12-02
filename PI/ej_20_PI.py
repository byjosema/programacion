from math import pi

radio = float(input("Introduce el radio: "))

longitud = round(2 * pi * radio, 2)

area = round(pi * radio ** 2, 2)

print("la longitud de la circunferencia es:", longitud, "y el area es: ", area)