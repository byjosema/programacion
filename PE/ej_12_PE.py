lista = []

while True:
    print("""
    1. Añadir un elemento a la lista.
    2. Cambiar el valor de un elemento de la lista.
    3. Eliminar un elemento de la lista.
    4. Eliminar todos los elementos de la lista.
    5. Mostrar los elementos de la lista.
    0. Salir del programa.
    """)
    opcion = input("Elija una opción: ")


    match opcion:
        case "1":
            añadir = input("Introduce el nuevo elemento: ")
            lista.append(añadir)
            print("La lista actualizada es:", lista)
        case "2":
            try:
                indice = int(input("Introduce el elemento que desea cambiar: "))
                cambio = input("Introduce el cambio: ")
                lista[indice] = cambio
            except ValueError:
                print("Indice no numerico.")
            except IndexError:
                print("Ese indice no existe en la lista.")
        case "3":
            indice = int(input("Introduce el elemento que desea borrar: "))
            print("Ha borrado el elemento:", lista.pop(indice))
        case "4":
            lista.clear()
            print("Ha borrado todos los elementos de la lista.")
        case "5":
            print(lista)
        case "0":
            print("Hasta la proxima")
            break
        case _:
            print("Esa opcion no esta en el menu")
