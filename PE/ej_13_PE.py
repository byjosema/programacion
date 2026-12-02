empleados = [('María', 'González', 1800.23),
('Javier', 'Ruiz', 1630.50),
('Jesús', 'Pérez', 2100.42),
('Rosa', 'Muñoz', 2240.78)]

i = 0

while i < len(empleados):
    
    empleado = empleados[i]
    
    nuevo = (empleado[0], empleado[1], round(empleado[2] * 1.1, 2) )
    
    empleados[i] = nuevo
    
    i +=1
print(empleados)

"""
Como las tuplas son inmutables, tenemos que, primero, seleccionar
el elemento que deseamos modificar (linea 10), después, creamos un
nuevo elemento al que le vamos a asignar el nombre, apellido y el
salario aumentado. Por ultimo, vamos a sustituir la antigüa tupla
por la nueva.
"""