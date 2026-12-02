try:
    anyo = int(input("Introduzca el año: "))

    a = (19 * (anyo % 19) + 24) %30

    b = (2 * (anyo % 4) + 4 * (anyo % 7) + 6 * a + 5) % 7

    dia = 22 + a + b
    if dia > 31:
        dia -= 31
        mes ="abril"
    else:
        mes = "marzo"
    print("Domingo", dia, "de", mes, "de", anyo)
except ValueError:
    print("Valor incorrecto")
