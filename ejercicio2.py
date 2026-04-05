#definimos las constantes de usuario
USUARIO = "alumno"
#creamos una variable con la clave para poder modificarla
clave = "python123"
#Definimos una bandera para el acceso
acceso = False
#creamos una variale para los intentos
intento = 0 
#generamos un bucle con 3 intentos para ingresar usuario y contraseña
while not(acceso) and intento <3:
    usuario = input (f"intento {intento+1}/3 - Usuario: ")
    clave_ingreso = input ("Clave: ")
    #validamos los datos
    if usuario == USUARIO and clave_ingreso == clave:
        #cambiamos la bandera
        acceso = True
        #damos mensaje de acceso
        print("Acceso concedido.\n")
    #si no son correctas las credenciales, sumamos un intento
    else:
        intento +=1
        #enviamos mensaje de error
        print ("Error: credenciales inválidas.\n")
#si concede acceso imprimos menu
if acceso:
    print ("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
    #generamos la variable opcion
    opcion = input ("Opción: ")
    #generamos un bucle con el valor 4 como salida
    while opcion != "4":
        #analizamos que sea un digito
        if not(opcion.isdigit()):
            print("Error: ingrese un número válido.")
        #si es un numero lo pasamos a entero
        else:
            opcion = int(opcion)
            #analizamos que este dentro del rango
            if opcion<1 or opcion>4:
                print ("opción fuera de rango.")
            #si es 1, mostramos estado de inscripcion
            elif opcion == 1:
                print("Inscripto")
            #si es 2 generamos nueva clave
            elif opcion == 2:
                #solicitamos nueva clave
                nueva_clave = input ("Nueva clave:")
                #analizamos si tiene al menos 6 caracteres
                while len(nueva_clave)<6:
                    print("mínimo 6 caracteres.")
                    nueva_clave = input ("Nueva clave:")
                #reingresamos nueva clave
                confirmacion_nueva_clave = input ("reingrese nueva clave: ")
                #comprobamos que la clave coincida
                if nueva_clave == confirmacion_nueva_clave:
                    #actualizamos la clave
                    clave = nueva_clave
                    #confirmamos al usuario el cambio de clave
                    print ("Clave cambiada correctamente.")
                #si no coincide la clave no actualizamos la clave
                else:
                    #avisamos al usuario el error
                    print ("La clave reingresada no coincide.")
            #si la opcion es la 3 damos mesaje motivacional
            elif opcion == 3:
                #escribimos mensaje
                print ("Segui adelante, que todo reto es una nueva manera de superarse.")
        #reimprimimos el menu
        print ("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir")
        #ingresamos nueva opcion
        opcion = input ("Opción: ")
#sino damos mensaje de error
elif not(acceso):
    print("Cuenta bloqueada")