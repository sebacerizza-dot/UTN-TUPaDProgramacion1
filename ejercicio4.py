#generamos las variables iniciales
import time
energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_cerradura = 0
#pedimos nombre de agente
agente = input ("Ingrese nombre de agente: ")
#validamos que san solo letras
while not(agente.isalpha()):
    agente = input ("ERROR, ingrese un nombre con solo letras: ")
#analizamos las condiciones para que el juego ocurra
while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3:
    #analizamos el bloqueo por alarma
    if alarma == True and tiempo <= 3:
        print ("bloqueo por alarma")
        break
    #mostramos el estado del agente
    print (f"""\nAgente {agente},
Energia: {energia}
Tiempo: {tiempo}
Cerraduras abiertas: {cerraduras_abiertas}

Opciones:
1. Forzar cerradura
2. Hackear panel
3. Descansar""")
    #elegimos una opcion
    opcion = input ("\nOpcion: ")
    opcion_es_valida = False
    #analizamos que sea un numero
    while not(opcion_es_valida):
        if opcion.isdigit():
            opcion = int(opcion)
            if opcion >= 1 and opcion <= 3:
                opcion_es_valida = True
                continue
        opcion = input ("valor erroneo (debe ser entre 1 y 3): ")
    #analizamos opcion 1
    if opcion == 1:
        #agregamos 1 cal contador de forzado de cerradura
        forzar_cerradura +=1
        #analizamos que no sea la tercera vez que fuerza la cerradura consecutiva
        if forzar_cerradura >= 3:
            #suena la alarma
            alarma = True
            print ("La cerradura se trabo. Alarma activada")
            energia -= 20
            tiempo -= 2
        #analizamos riesgo de alarma con energia menor a 40
        elif energia < 40:
            numero = input ("Riesgo de alarma, ingrese un numero entre 1 y 3: ")
            #analizamos que sea un numero
            numer_valido = False
            while not(numer_valido):
                if numero.isdigit():
                    numero = int(numero)
                    if numero >= 1 and numero <= 3:
                        numer_valido = True
                        continue
                numero2 = input ("valor erroneo (debe ser entre 1 y 3): ")
            #analizamos si elige el numero 3, activa alarma
            if numero == "3":
                alarma = True
                print ("Alarma activada")
            #sino, abre 1 cerradura
            else:
                cerraduras_abiertas += 1
                energia -= 20
                tiempo -= 2
                print ("Cerradura abierta")
        #si la energia es mayor a 40 abre 1 cerradura
        else:
            cerraduras_abiertas += 1
            energia -= 20
            tiempo -= 2
            print ("Cerradura abierta")
    #analizamos la opcion 2, reseteamos el forzado de cerradura y bajamos energia y tiempo
    elif opcion == 2:
        energia -= 10
        tiempo -= 3
        forzar_cerradura = 0
        #generamos un bucle for para mostrar el progreso
        for c in range(4):
            codigo_parcial += "*"
            time.sleep (1)
            print (f"Hackeando {codigo_parcial}.")
        #si el codigo tiene 8 caracteres 0 mas, abrimos 1 cerradura y lo reseteamos
        if len(codigo_parcial) >=8:
            cerraduras_abiertas += 1
            codigo_parcial = ""
            print ("Cerradura abierta")
    #analizamos la opcion 3, sumamos energia, reseteamos el forzado de cerradura y bajamos tiempo
    elif opcion ==3:
        #si no se activo la alarma, el agente descansa
        if alarma == False:
            energia +=15
            if energia >= 100:
                energia = 100
            tiempo -= 1
            print ("Haz descansado, ahora a volver a intertalo.")
        #si la alarma esta activa, el agente no puede descansar
        else:
            energia -= 10
            tiempo -= 1
            print ("La alarma esta activa, no hay tiempo para descansar. Apurate!")
#si abrio las 3 cerraduras victoria
if cerraduras_abiertas ==3:
    print ("VICTORIA")
#si se quedo sin energia o timepo derrota
elif energia <= 0 or tiempo <= 0:
    print ("DERROTA")
else:
    print("DERROTA (bloqueo)")




