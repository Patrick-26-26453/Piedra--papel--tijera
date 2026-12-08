#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Dec  7 20:25:50 2026

@author: josuetrujillo
"""
#importamos la libreria para generar elecciones aleatorias
import random 

print("================================")
print("JUEGO PIEDRA,PAPEL O TIJERA")
print("================================")
#Definimos las opciones disponibles del juego
opciones = ["piedra", "papel", "tijera"]

victorias_jugador = 0
victorias_computadora = 0
empates = 0
#Bucle principal que permite repetir el juego 
while True:
    
    jugador = input("\nElige piedra, papel o tijera: ").lower()
    #Validamos que la opcion ingresada sea correcta
    if jugador not in opciones:
        print("Opcion no valida. Intenta nuevamente.")
        continue 
    #Generamos la eleccion aleatoria de la computadora
    computadora = random.choice(opciones)
    
    print("Tu eleccion:", jugador)
    print("Eleccion de la computadora:", computadora)
    #Comparamos las elecciones para determinar el ganador 
    if jugador == computadora:
        print("¡Es un empate!")
        empates += 1
    elif(jugador == "piedra" and computadora == "tijera") or \
        (jugador == "papel" and computadora == "piedra") or \
        (jugador == "tijera" and computadora == "papel"):
        print("¡Ganaste!")
        victorias_jugador += 1
    else:
       print("¡Ganó la computadora!")
       victorias_computadora += 1
       #Mostramos el marcador acutualizado de la partida
    print("\n===== MARCADOR =====")
    print("Victorias del jugador:", victorias_jugador)
    print("Victorias de la computadora", victorias_computadora)
    print("Empates", empates)
    print("====================")
       
    #Preguntamos al jugador si desea jugar otra ronda
    continuar = input("\n¿Deseas jugar otra vez? (si/no): ").lower()
        
    if continuar != "si":
        #Finalizamos el juego si el usuario decide no continuar 
       print("Gracias por jugar.")
       break
        
