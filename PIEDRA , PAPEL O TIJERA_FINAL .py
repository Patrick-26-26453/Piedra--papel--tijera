#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 20:25:50 2026

@author: josuetrujillo
"""
#importamos la libreria para generar elecciones aleatorias
import random 

# Funcion para mostrar el encabezado
def mostrar_encabezado():
    print("================================")
    print("JUEGO PIEDRA, PAPEL O TIJERA")
    print("================================")

mostrar_encabezado()

# Funcion para determinar el ganador
def determinar_ganador(jugador, computadora):
   if jugador == computadora:
       return "Empate"
   elif (jugador == "piedra" and computadora == "tijera") or \
        (jugador == "papel" and computadora == "piedra") or \
        (jugador == "tijera" and computadora == "papel"):
       return "Victoria"
   else:
       return "Derrota"
   
# Funcion para generar una jugada adaptativa
def elegir_computadora():
   if len(historial) < 3:
       return random.choice(opciones)

   frecuencia = {
       "piedra": 0,
       "papel": 0,
       "tijera": 0
    }

   for ronda in historial:
       frecuencia[ronda["jugador"]] += 1

   favorita = max(frecuencia, key=frecuencia.get)

   if favorita == "piedra":
       return "papel"
   elif favorita == "papel":
       return "tijera"
   else:
       return "piedra"

# Funcion para mostrar el marcador
def mostrar_marcador(marcador):
    print("\n===== MARCADOR =====")
    print("Victorias del jugador:", marcador["victorias_jugador"])
    print("Victorias de la computadora:", marcador["victorias_computadora"])
    print("Empates:", marcador["empates"])
    print("====================")
    
# Funcion para mostrar el historial
def mostrar_historial(historial):
   print("\n===== HISTORIAL =====")

   if not historial:
       print("No hay rondas registradas.")
   else:
       for numero, ronda in enumerate(historial, start=1):
           print("Ronda:", numero)
           print("Jugador:", ronda["jugador"])
           print("Computadora:", ronda["computadora"])
           print("Resultado:", ronda["resultado"])
           print("--------------------")

        
# Funcion para mostrar el menu principal
def mostrar_menu():
    print("\n===== MENU PRINCIPAL =====")
    print("1. Modo libre")
    print("2. Al mejor de 3")
    print("3. Al mejor de 5")
    print("4. Consultar marcador")
    print("5. Consultar historial")
    print("6. Reiniciar estadisticas")
    print("7. Salir")
    
# Funcion para jugar por victorias
def jugar_competitivo(meta):
    puntos_jugador = 0
    puntos_computadora = 0

    while puntos_jugador < meta and puntos_computadora < meta:
        jugador = input("\nElige piedra, papel o tijera: ").lower()

        if jugador not in opciones:
            print("Opcion no valida.")
            continue

        computadora = elegir_computadora()

        print("Tu eleccion:", jugador)
        print("Eleccion de la computadora:", computadora)

        resultado = determinar_ganador(jugador, computadora)
        
        if resultado == "Empate":
            print("¡Es un empate!")
            marcador["empates"] += 1

        elif resultado == "Victoria":
            print("¡Ganaste la ronda!")
            puntos_jugador += 1
            marcador["victorias_jugador"] += 1

        else:
            print("¡Gano la computadora!")
            puntos_computadora += 1
            marcador["victorias_computadora"] += 1

        # Guardamos los datos de la ronda
        historial.append({
            "jugador": jugador,
            "computadora": computadora,
            "resultado": resultado
        })

        # Mostramos los puntos de la partida
        print("Puntos del jugador:", puntos_jugador)
        print("Puntos de la computadora:", puntos_computadora)

    # Anunciamos al ganador final
    if puntos_jugador == meta:
        print("\n¡Ganaste la partida!")
    else:
        print("\n¡La computadora gano la partida!")
        

# Definimos una tupla con las opciones del juego
opciones = ("piedra", "papel", "tijera")

# Diccionario para almacenar las estadisticas
marcador = {
    "victorias_jugador": 0,
    "victorias_computadora": 0,
    "empates": 0
}

#Lista para almacenar el historial
historial = []

def jugar_libre():

#Bucle principal que permite repetir el juego 
    while True:
        
        jugador = input("\nElige piedra, papel o tijera: ").lower()
        #Validamos que la opcion ingresada sea correcta
        if jugador not in opciones:
            print("Opcion no valida. Intenta nuevamente.")
            continue 
        #Generamos la eleccion aleatoria de la computadora
        computadora = elegir_computadora()
        
        print("Tu eleccion:", jugador)
        print("Eleccion de la computadora:", computadora)
        #Comparamos las elecciones para determinar el ganador 
        
        # Llamamos a la funcion para determinar el resultado
        
        resultado = determinar_ganador(jugador, computadora)
        if resultado == "Empate":
           print("¡Es un empate!")
           marcador["empates"] += 1
    
        elif resultado == "Victoria":
           print("¡Ganaste!")
           marcador["victorias_jugador"] += 1
    
        else:
           print("¡Ganó la computadora!")
           marcador["victorias_computadora"] += 1
    
        # Guardamos los datos de cada ronda
        historial.append({
            "jugador": jugador,
            "computadora": computadora,
            "resultado": resultado
        })
    
        # Mostramos el marcador actualizado
        mostrar_marcador(marcador)
        
    
        # Mostramos el historial de rondas
        mostrar_historial(historial)
           
      
        #Preguntamos al jugador si desea jugar otra ronda
        continuar = input("\n¿Deseas jugar otra vez? (si/no): ").lower()
            
        while continuar not in ("si", "no"):
           print("Respuesta no valida.")
           continuar = input("Escribe si o no: ").lower()
        
        if continuar != "si":
            #Finalizamos el juego si el usuario decide no continuar 
           print("Gracias por jugar.")
           break
       
# Bucle principal del menu
while True:
    mostrar_menu()
    opcion = input("Selecciona una opcion: ")

    if opcion == "1":
        jugar_libre()

    elif opcion == "2":
        jugar_competitivo(2)

    elif opcion == "3":
        jugar_competitivo(3)

    elif opcion == "4":
        mostrar_marcador(marcador)

    elif opcion == "5":
        mostrar_historial(historial)

    elif opcion == "6":
        marcador["victorias_jugador"] = 0
        marcador["victorias_computadora"] = 0
        marcador["empates"] = 0
        historial.clear()
        print("Estadisticas reiniciadas correctamente.")

    elif opcion == "7":
        print("Gracias por jugar.")
        break

    else:
        print("Opcion no disponible.")




        
