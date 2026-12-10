def nota_curso() -> None:
    i = 0
    notas = []
    while i < 3:
        notas_usuario = int(input("Introduce las notas de cada trimestre: "))
        notas.append(notas_usuario)
        i += 1
    notas_sum = sum(notas)
    nota_boletin = round(notas_sum / 3)
    nota_exp = notas_sum / 3
    print(nota_boletin, nota_exp)
print(nota_curso())