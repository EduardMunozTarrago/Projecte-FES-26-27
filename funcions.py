# SmartIoT - funcions del programa
# Cada funció porta el número i el responsable acordats al repartiment.

import random

# Límits de cada entorn. Els valors iguals al límit es consideren correctes.
OFICINES = {
    "nom": "Oficines",
    "temperatura_minima": 20.0,
    "temperatura_maxima": 26.0,
    "humitat_minima": 30.0,
    "humitat_maxima": 60.0,
}

SALA_SERVIDORS = {
    "nom": "Sala de servidors",
    "temperatura_minima": 18.0,
    "temperatura_maxima": 27.0,
    "humitat_minima": 40.0,
    "humitat_maxima": 60.0,
}

# Identificadors dels sensors virtuals
SENSORS = ["S1", "S2", "S3"]


# ---------------------------------------------------------------
# Funcions 1-6: Eduard Muñoz
# ---------------------------------------------------------------

# 1. Demana una opció fins que sigui una de les vàlides
def llegir_opcio(opcions_valides):
    opcio = input("Tria una opció: ")

    while opcio not in opcions_valides:
        print("Opció no vàlida. Torna-ho a provar.")
        opcio = input("Tria una opció: ")

    return opcio


# 2. Menú d'entorn. Retorna el diccionari de l'entorn triat
def triar_entorn():
    print()
    print("=== SmartIoT ===")
    print("1. Oficines")
    print("2. Sala de servidors")

    opcio = llegir_opcio(["1", "2"])

    if opcio == "1":
        return OFICINES
    else:
        return SALA_SERVIDORS


# 3. Mostra el nom de l'entorn i els seus límits
def mostrar_limits(entorn):
    print()
    print("Entorn seleccionat:", entorn["nom"])
    print("  Temperatura:", entorn["temperatura_minima"], "-", entorn["temperatura_maxima"], "°C")
    print("  Humitat:", entorn["humitat_minima"], "-", entorn["humitat_maxima"], "%")


# 4. Menú principal. Retorna "1", "2", "3" o "4"
def triar_opcio_menu():
    print()
    print("Menú principal")
    print("1. Fer una ronda")
    print("2. Consultar l'historial")
    print("3. Desar les dades")
    print("4. Sortir")

    opcio = llegir_opcio(["1", "2", "3", "4"])
    return opcio


# 5. Algorisme de classificació per llindars
def comprovar_valor(valor, minim, maxim):
    if valor < minim:
        return "baix"
    elif valor > maxim:
        return "alt"
    else:
        return "correcte"


# 6. main() és a main.py


# ---------------------------------------------------------------
# Funcions 7-13: Arnau Recio
# ---------------------------------------------------------------

# Classe Sensor
#   7. __init__(self, identificador): guarda l'identificador i posa
#      temperatura i humitat a 0.0 i bateria a 0.
#   8. actualitzar(self, temperatura, humitat, bateria): canvia els tres valors.
#   9. mostrar(self): imprimeix "  Sensor S1 -> 22.5 °C | 45.0 % | bateria 90 %".

# 10. crear_sensors(identificadors) -> llista d'objectes Sensor

# 11. generar_fitxer_numeros(nom_fitxer, quantitat) -> res
#     Escriu "quantitat" línies "temperatura;humitat;bateria" amb random
#     (temperatura 16-29, humitat 25-65, bateria 0-100).

# 12. llegir_numeros(nom_fitxer) -> llista de [temperatura, humitat, bateria]
#     Si el fitxer no existeix, ho avisa i retorna [].

# 13. assignar_lectures(sensors, numeros, posicio) -> nova posició
#     Dona a cada sensor la lectura de numeros[posicio]. Al final de la llista torna a 0.


# ---------------------------------------------------------------
# Funcions 14-18: Gerard Fernández
# ---------------------------------------------------------------

# 14. analitzar_sensor(sensor, entorn) -> llista d'avisos (textos)
#     Mostra el sensor i fa servir comprovar_valor (funció 5) per a
#     temperatura i humitat.

# 15. fer_ronda(sensors, entorn, historial, numero_ronda) -> total d'avisos

# 16. afegir_a_historial(historial, numero_ronda, entorn, sensor, avisos) -> res

# 17. mostrar_historial(historial) -> res

# 18. guardar_historial(historial, nom_fitxer) -> res
