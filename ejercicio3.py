#generamos las variables con los turnos
lunes1 , lunes2 , lunes3 , lunes4 = "" , "" , "" , ""
martes1 , martes2, martes3 = "" , "" , ""
#solicitamos nombre de operador
operador = input ("ingrese nombre operador: ")
#validamos con while que sean letras
while not (operador.isalpha()):
    operador = input("ERROR, por favor, ingrese el nombre del operador (solo letras): ")
#imprimimos menu
print("""1. Reservar turno
2. Cancelar turno (por nombre)
3. Ver agenda del día
4. Ver resumen general
5. Cerrar sistema
""")
#generamos un ingreso para elegir el menu
opcion = input ("Opcion: ")
while opcion != "5":
    #analizamos que sea un digito
    if not(str(opcion).isdigit()):
        print("Error: ingrese un número válido.")
    #si es un numero lo pasamos a entero
    else:
        opcion = int(opcion)
        #analizamos que este dentro del rango
        if opcion<1 or opcion>5:
            print ("opción fuera de rango.")
        #analizamos si eligio la opcion 1
        elif opcion == 1:
            #hacemos que elija el dia
            dia = input ("Elegir día (1=Lunes, 2=Martes): ")
            #solicitamos nombre de paciente
            paciente = input ("ingrese nombre de paciente: ")
            #analizamos que sea solo letras
            while not (paciente.isalpha()):
                paciente = input("ERROR, por favor, ingrese el nombre del paciente (solo letras): ")
            #analizamos que ese paciente no este repetido ese dia
            if dia == "1":
                if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                    print ("El paciente ya tiene un turno ese dia.")
                #sino agregamos el paciente al primer turno vacio
                elif lunes1 == "":
                    lunes1 = paciente
                    print ("Turno agendado: lunes 1")
                elif lunes2 == "":
                    lunes2 = paciente
                    print ("Turno agendado: lunes 2")
                elif lunes3 == "":
                    lunes3 = paciente
                    print ("Turno agendado: lunes 3")
                elif lunes4 == "":
                    lunes4 = paciente
                    print ("Turno agendado: lunes 4")
                #sino avisamos que estan todos los turnos ocupados
                else:
                    print ("Todos los turnos estan ocupados.")
            elif dia == "2":
                if paciente == martes1 or paciente == martes2 or paciente == martes3:
                    print ("El paciente ya tiene un turno ese dia.")
                elif martes1 == "":
                    martes1 = paciente
                    print ("Turno agendado: martes 1")
                elif martes2 == "":
                    martes2 = paciente
                    print ("Turno agendado: martes 2")
                elif martes3 == "":
                    martes3 = paciente
                    print ("Turno agendado: martes 3")
                #sino avisamos que estan todos los turnos ocupados
                else:
                    print ("Todos los turnos estan ocupados.")
        #analizamos la opcion 2
        elif opcion == 2:
            #elegimos el dia que quiere cancelar
            dia = input ("Elegir día (1=Lunes, 2=Martes): ")
            #solicitamos nombre de paciente
            paciente = input ("ingrese nombre de paciente: ")
            #analizamos que sea solo letras
            while not (paciente.isalpha()):
                paciente = input("ERROR, por favor, ingrese el nombre del paciente (solo letras): ")
            #analizamos que ese paciente este ese dia
            if dia == "1":
                if lunes1 == paciente:
                    lunes1 = ""
                    print ("Turno liberado: lunes 1")
                elif lunes2 == paciente:
                    lunes2 = ""
                    print ("Turno liberado: lunes 2")
                elif lunes3 == paciente:
                    lunes3 = ""
                    print ("Turno liberado: lunes 3")
                elif lunes4 == paciente:
                    lunes4 = ""
                    print ("Turno liberado: lunes 4")
                #sino avisamos que el paciente no tiene turno
                else:
                    print ("El paciente no tiene un turno ese dia.")
            elif dia == "2":
                if martes1 == paciente:
                    martes1 = ""
                    print ("Turno liberado: martes 1")
                elif martes2 == paciente:
                    martes2 = ""
                    print ("Turno liberado: martes 2")
                elif martes3 == paciente:
                    martes3 = ""
                    print ("Turno liberado: martes 3")
                #sino avisamos que el paciente no tiene turno
                else:
                    print ("El paciente no tiene un turno ese dia.")
        #analizamos la opcion 3
        elif opcion == 3:
            #elegimos el dia
            dia = input ("Elegir día (1=Lunes, 2=Martes)")
            #si el dia es 1 imprimimos los turnos del lunes
            if dia == "1":
                if not lunes1:
                    print ("\nLunes 1: vacio.")
                else:
                    print (f"Lunes 1: {lunes1}")
                if not lunes2:
                    print ("Lunes 2: vacio.")
                else:
                    print (f"Lunes 2: {lunes2}")
                if not lunes3:
                    print ("Lunes 3: vacio.")
                else:
                    print (f"Lunes 3: {lunes3}")
                if not lunes4:
                    print ("Lunes 4: vacio.")
                else:
                    print (f"Lunes 4: {lunes4}\n")
            #si el dia es 2 imprimimos los turnos del martes
            elif dia == "2":
                if not martes1:
                    print ("\nMartes 1: vacio.")
                else:
                    print (f"Martes 1: {martes1}")
                if not martes2:
                    print ("Martes 2: vacio.")
                else:
                    print (f"Martes 2: {martes2}")
                if not martes3:
                    print ("Martes 3: vacio.")
                else:
                    print (f"Martes 3: {martes3}\n")
        #analizamos la opcion 4
        elif opcion == 4:
            #analizamos cuantos turnos tiene cada dia, generamos 2 variables con la cantidad de turnos
            turnos_lunes = 0
            turnos_martes = 0
            #imprimimos resumen general
            print ("Resumen general de turnos:")
            if not lunes1:
                print ("\nLunes 1: vacio.")
            else:
                turnos_lunes += 1
                print (f"Lunes 1: {lunes1}")
            if not lunes2:
                print ("Lunes 2: vacio.")
            else:
                turnos_lunes += 1
                print (f"Lunes 2: {lunes2}")
            if not lunes3:
                print ("Lunes 3: vacio.")
            else:
                turnos_lunes += 1
                print (f"Lunes 3: {lunes3}")
            if not lunes4:
                print ("Lunes 4: vacio.")
            else:
                turnos_lunes += 1
                print (f"Lunes 4: {lunes4}\n")
            if not martes1:
                print ("\nMartes 1: vacio.")
            else:
                turnos_martes += 1
                print (f"Martes 1: {martes1}")
            if not martes2:
                print ("Martes 2: vacio.")
            else:
                turnos_martes += 1
                print (f"Martes 2: {martes2}")
            if not martes3:
                print ("Martes 3: vacio.")
            else:
                turnos_martes += 1
                print (f"Martes 3: {martes3}\n")
            #analizamos si el lunes hay mas turnos que el martes
            if turnos_lunes > turnos_martes:
                print ("El dia con mas turnos es el lunes.")
            #analizamos si hay mas turnos el martes
            elif turnos_lunes < turnos_martes:
                print ("El dia con mas turnos es el martes.")
            #sino, hay la misma cantidad del turnos ambos dias
            else:
                print ("Hay la misma cantidad de turnos ambos dias")
    #imprimimos menu
    print("""\n1. Reservar turno
2. Cancelar turno (por nombre)
3. Ver agenda del día
4. Ver resumen general
5. Cerrar sistema
""")
    #elegimos una nueva opcion
    opcion = input ("\nOpcion: ")
            

