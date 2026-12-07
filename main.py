# SmartIoT - monitor de sensors IoT per a oficines i sales de servidors

import funcions


# 6. Flux principal del programa (Eduard Muñoz)
def main():
    entorn = funcions.triar_entorn()
    funcions.mostrar_limits(entorn)

    # Lectures del fitxer numeros.txt (funcions 11 i 12, Arnau Recio)
    # numeros = funcions.llegir_numeros(funcions.FITXER_NUMEROS)
    # if numeros == []:
    #     funcions.generar_fitxer_numeros(funcions.FITXER_NUMEROS, funcions.QUANTITAT_LECTURES)
    #     numeros = funcions.llegir_numeros(funcions.FITXER_NUMEROS)

    # Sensors (funció 10, Arnau Recio)
    # sensors = funcions.crear_sensors(funcions.SENSORS)

    historial = []
    posicio = 0
    numero_ronda = 0

    opcio = funcions.triar_opcio_menu()
    while opcio != "4":
        if opcio == "1":
            numero_ronda = numero_ronda + 1
            # Funció 13 (Arnau Recio) i funció 15 (Gerard Fernández)
            # posicio = funcions.assignar_lectures(sensors, numeros, posicio)
            # funcions.fer_ronda(sensors, entorn, historial, numero_ronda)
            print("Ronda", numero_ronda, "pendent de programar.")
        elif opcio == "2":
            # Funció 17 (Gerard Fernández)
            # funcions.mostrar_historial(historial)
            print("Consulta de l'historial pendent de programar.")
        elif opcio == "3":
            # Funció 18 (Gerard Fernández)
            # funcions.guardar_historial(historial, funcions.FITXER_HISTORIAL)
            print("Desar l'historial pendent de programar.")

        opcio = funcions.triar_opcio_menu()

    print()
    print("Fins aviat!")


main()
