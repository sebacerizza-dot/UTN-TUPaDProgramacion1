#solicitamos nombre gladiador
gladiador = input ("""--- BIENVENIDO A LA ARENA ---
Nombre del Gladiador: """)
#validamos el nombre
while not(gladiador.isalpha()):
    print ("Error: Solo se permiten letras")
    gladiador = input ("Nombre del Gladiador:  ")

#definimos variables
Vida_del_Gladiador = 100
Vida_del_Enemigo = 100 
Pociones_de_Vida = 3 
Daño_base_Ataque_Pesado = 15
Daño_base_del_enemigo = 12
Turno_Gladiador = True 

#mostramos la vida actual de ambos, las pociones restantes y el menu
print ("=== INICIO DEL COMBATE ===")

#iniciamos ciclo de combate mientras ambos combatientes tengan puntos de vida
while Vida_del_Gladiador > 0 and Vida_del_Enemigo >0:
    #imprimimos los datos
    print(f"""{gladiador} (HP: {Vida_del_Gladiador}) vs Enemigo (HP: {Vida_del_Enemigo}) | Pociones: {Pociones_de_Vida}
Elige accion:
1. Ataque Pesado
2. Rafaga Veloz
3. Curar""")
    #seleccionamos una opcion
    opcion = input ("Opcion: ")
    #validamos la opcion
    opcion_es_valida = False
    while not(opcion_es_valida):
        if opcion.isdigit():
            opcion = int(opcion)
            if opcion >= 1 and opcion <= 3:
                opcion_es_valida = True
            continue
    #analizamos para opcion 1 ataque pesado
    if opcion == 1:
        print ("Inicias Ataque Pesado")
        if Vida_del_Enemigo < 20:
            print ("Golpe Critico")
            Vida_del_Enemigo -= 1.5*Daño_base_Ataque_Pesado
            print (f"¡Atacaste al enemigo por {1.5*Daño_base_Ataque_Pesado} puntos de daño!")
        else:
            Vida_del_Enemigo -= Daño_base_Ataque_Pesado
            print (f"¡Atacaste al enemigo por {Daño_base_Ataque_Pesado} puntos de daño!")
    #analizamos para opcion 2 ataque rafaga
    elif opcion == 2:
        for c in range (3):
            Vida_del_Enemigo -= 5
            print ("> Golpe conectado por 5 de daño")
    #analizamos para opcion 3 curar
    elif opcion == 3:
        if Pociones_de_Vida > 0:
            Vida_del_Gladiador += 30
            if Vida_del_Gladiador > 100:
                Vida_del_Gladiador = 100
            Pociones_de_Vida -= 1
            print (f"Te has curado. Tu HP:{Vida_del_Gladiador}")
        else:
            print ("¡No quedan pociones!")
    #turno del enemigo
    Vida_del_Gladiador -= 12
    print ("¡El enemigo te atacó por 12 puntos de daño!")
    #mostramos la vida actual de ambos, las pociones restantes y el menu
    print ("=== NUEVO TURNO ===") 

#veo quien sigue con vida
if Vida_del_Gladiador >0:
    print (f"¡VICTORIA! {gladiador} ha ganado la batalla.")
else:
    print ("DERROTA. Has caído en combate.")
    




