num = int(input("introduce un número: "))

i = 1
cuantos = 0
while i <= num:
    if num % i == 0:
        cuantos += 1
    
    i += 1
    
if cuantos == 2:
    print("Es primo")
else:
    print("No es primo")