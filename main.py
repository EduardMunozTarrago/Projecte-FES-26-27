# SmartIoT - monitor de sensors IoT per a oficines i sales de servidors

import os

import funcions


# 6. Flux principal del programa (Eduard Muñoz)
def main():
    # Treballa a la carpeta del programa, per trobar sempre els mateixos fitxers
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    entorn = funcions.triar_entorn()
    funcions.mostrar_limits(entorn)

    # Historial desat en execucions anteriors (funció 19)
    historial = funcions.llegir_historial(funcions.FITXER_HISTORIAL)

    # La numeració continua des de l'última ronda desada
    numero_ronda = 0
    for entrada in historial:
        if entrada["ronda"] > numero_ronda:
            numero_ronda = entrada["ronda"]

    if historial == []:
        print("No hi ha historial anterior. Es comença de zero.")
    else:
        print("S'ha carregat l'historial anterior:", len(historial), "lectures. Última ronda:", numero_ronda)

    # Lectures del fitxer numeros.txt (funcions 11 i 12, Arnau Recio)
    numeros = funcions.llegir_numeros(funcions.FITXER_NUMEROS)
    if numeros == []:
        funcions.generar_fitxer_numeros(funcions.FITXER_NUMEROS, funcions.QUANTITAT_LECTURES)
        numeros = funcions.llegir_numeros(funcions.FITXER_NUMEROS)
        print("S'ha creat", funcions.FITXER_NUMEROS, "amb", len(numeros), "lectures noves.")
    else:
        print("S'han llegit", len(numeros), "lectures de", funcions.FITXER_NUMEROS)

    # Sensors (funció 10, Arnau Recio)
    sensors = funcions.crear_sensors(funcions.SENSORS)
    print("Sensors preparats:", len(sensors))

    # Continua llegint numeros.txt on es va quedar: cada ronda
    # gasta una lectura per sensor
    posicio = (numero_ronda * len(sensors)) % len(numeros)

    # Passa a False quan es fa una ronda i a True quan es desa
    desat = True

    opcio = funcions.triar_opcio_menu()
    while opcio != "6":
        if opcio == "1":
            numero_ronda = numero_ronda + 1
            # Funció 13 (Arnau Recio) i funció 15 (Gerard Fernández)
            posicio = funcions.assignar_lectures(sensors, numeros, posicio)
            funcions.fer_ronda(sensors, entorn, historial, numero_ronda)
            desat = False
        elif opcio == "2":
            # Funció 17 (Gerard Fernández)
            funcions.mostrar_historial(historial)
        elif opcio == "3":
            # Funció 21 i funció 17
            amb_avisos = funcions.filtrar_amb_avisos(historial)
            if amb_avisos == []:
                print("No hi ha cap lectura amb avisos.")
            else:
                funcions.mostrar_historial(amb_avisos)
        elif opcio == "4":
            # Funcions 22 i 23
            funcions.mostrar_estadistiques(historial)
        elif opcio == "5":
            # Funció 18 (Gerard Fernández)
            if historial == []:
                print("No hi ha cap ronda per desar.")
            elif desat == True:
                print("No hi ha canvis per desar.")
            elif funcions.guardar_historial(historial, funcions.FITXER_HISTORIAL):
                print("S'han desat", len(historial), "lectures a", funcions.FITXER_HISTORIAL)
                desat = True

        opcio = funcions.triar_opcio_menu()

    # Funció 24: avisa si hi ha rondes sense desar
    if desat == False:
        resposta = funcions.preguntar_desar()
        if resposta == "s":
            if funcions.guardar_historial(historial, funcions.FITXER_HISTORIAL):
                print("S'han desat", len(historial), "lectures a", funcions.FITXER_HISTORIAL)
            else:
                print("Les rondes noves no s'han pogut desar.")

    print()
    print("Fins aviat!")


main()
