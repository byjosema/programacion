#a)
a = int(input("Introduzca el valor de a: "))

b = int(input("Introduzca el valor de b: "))

try:
    print(a / b)
except ZeroDivisionError:
    print("El denominador (b) es 0, error.")    



#b)

from math import sqrt

a = int(input("Introduzca el valor de a: "))

b = int(input("Introduzca el valor de b: "))

c = int(input("Introduzca el valor de c: "))

raiz = b**2 -4 * a * c

if raiz >= 0 and a != 0:
    resultadoPos = (-b + sqrt(raiz)) / (2 * a)
    resultadoNeg = (-b - sqrt(raiz)) / (2 * a)
    
    print(resultadoPos, resultadoNeg)
elif a == 0:
    print("No tiene solución ya que a = 0 y no se puede dividir entre 0")
else:
    print("No tiene solución ya que el resultado dentro de la raiz es negativo")
    
#d)

i = 1

n = int(input("Introduzca un número: "))

if n <= 0:
    print("El numero debe ser mayor o distinto a 0.")
else:
    while i <= n:
        if n % i == 0:
            print(i)
        i += 1