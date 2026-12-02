a2 = int(input("Introduzca el valor de a2: "))

a1 = int(input("Introduzca el valor de a1: "))

a0 = int(input("Introduzca el valor de a0: "))

print(a2, "x^2", " + ",a1 ,"x", " + ", a0, sep='')

x = int(input("Introduzca el valor de x: "))

polinomio = (a2 * x ** 2) + (a1 * x) + a0

print("p","(" , x,") = ", polinomio, sep='')