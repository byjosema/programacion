longitud_tibia = 35

sexo = "M" #Si es "H", es varon; si es "M", es mujer

edad = 12

altura_varon = 69.089 + 2.232 * longitud_tibia

altura_mujer = 61.412 + 2.317 * longitud_tibia


    

calcular_altura = altura_varon if sexo == "H" and edad < 30 else \
                  altura_varon - (0.06 * (edad - 29)) if sexo == "H" and edad >= 30 \
                  else altura_mujer if sexo == "M" and edad < 30 else \
                  altura_mujer - (0.06 * (edad - 29))


"""
if sexo == True and edad < 30:
    
    print(altura_varon)
    
elif sexo == True and edad >= 30:
    
    print(altura_varon-(0.06 * (edad-29)))

elif sexo == False and edad < 30:
    
    print(altura_mujer)

else:
    print(altura_mujer-(0.06 * (edad-29)))
"""