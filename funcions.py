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

# Fitxers del programa
FITXER_NUMEROS = "numeros.txt"
FITXER_HISTORIAL = "historial.txt"

# Quantes lectures es generen a numeros.txt i amb quins marges
QUANTITAT_LECTURES = 300
TEMPERATURA_MINIMA_FITXER = 16.0
TEMPERATURA_MAXIMA_FITXER = 29.0
HUMITAT_MINIMA_FITXER = 25.0
HUMITAT_MAXIMA_FITXER = 65.0

# Per sota d'aquest percentatge de bateria es mostra un avís
BATERIA_MINIMA = 20


# Funcions 1-6: Eduard Muñoz

# 1. Demana una opció fins que sigui una de les vàlides
def llegir_opcio(opcions_valides):
    opcio = input("Tria una opció: ")

    while opcio not in opcions_valides:
        print("Opció no vàlida. Torna-ho a provar.")
        opcio = input("Tria una opció: ")

    return opcio


# 2. Menú d'entorn. Retorna el diccionari de l'entorn triat
def triar_entorn():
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


# 4. Menú principal. Retorna una opció de "1" a "6"
def triar_opcio_menu():
    print()
    print("Menú principal")
    print("1. Fer una ronda")
    print("2. Consultar l'historial")
    print("3. Veure només les lectures amb avisos")
    print("4. Veure les estadístiques")
    print("5. Desar les dades")
    print("6. Sortir")

    opcio = llegir_opcio(["1", "2", "3", "4", "5", "6"])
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


# Funcions 7-13: Arnau Recio
# Cobreixen els requisits 2 (simulació dels sensors) i 3 (visualització
# de les lectures) de la 2a entrega de SmartCONTROL.

# Classe Sensor. Cada objecte té quatre atributs:
#   self.identificador -> text, per exemple "S1"
#   self.temperatura   -> decimal, comença a 0.0
#   self.humitat       -> decimal, comença a 0.0
#   self.bateria       -> enter, comença a 0
class Sensor:

    # 7. Guarda l'identificador i posa els valors inicials
    def __init__(self, identificador):
        self.identificador = identificador
        self.temperatura = 0.0
        self.humitat = 0.0
        self.bateria = 0

    # 8. Canvia temperatura, humitat i bateria pels valors nous
    def actualitzar(self, temperatura, humitat, bateria):
        self.temperatura = temperatura
        self.humitat = humitat
        self.bateria = bateria

    # 9. Requisit 3: mostra identificador, temperatura, humitat i bateria
    #    Imprimeix "  Sensor S1 -> 22.5 °C | 45.0 % | bateria 90 %"
    def mostrar(self):
        print("  Sensor", self.identificador, "->", self.temperatura, "°C |",
              self.humitat, "% | bateria", self.bateria, "%")


# 10. Rep la llista SENSORS. Retorna una llista d'objectes Sensor
def crear_sensors(identificadors):
    sensors = []

    for identificador in identificadors:
        sensor = Sensor(identificador)
        sensors.append(sensor)

    return sensors


# 11. Requisit 2: simula les lectures dels sensors. Els marges fan que
#     surtin valors dins i fora dels límits dels dos entorns.
#     Escriu "quantitat" línies "temperatura;humitat;bateria" amb random.
#     Marges: TEMPERATURA_MINIMA_FITXER - TEMPERATURA_MAXIMA_FITXER,
#     HUMITAT_MINIMA_FITXER - HUMITAT_MAXIMA_FITXER i bateria 0 - 100.
#     No retorna res
def generar_fitxer_numeros(nom_fitxer, quantitat):
    with open(nom_fitxer, "w") as fitxer:
        for i in range(quantitat):
            temperatura = round(random.uniform(TEMPERATURA_MINIMA_FITXER, TEMPERATURA_MAXIMA_FITXER), 1)
            humitat = round(random.uniform(HUMITAT_MINIMA_FITXER, HUMITAT_MAXIMA_FITXER), 1)
            bateria = random.randint(0, 100)
            fitxer.write(str(temperatura) + ";" + str(humitat) + ";" + str(bateria) + "\n")


# 12. Retorna una llista de lectures [temperatura, humitat, bateria],
#     per exemple [[22.5, 45.0, 90], [27.3, 61.2, 15]].
#     Si el fitxer no existeix, ho avisa i retorna [].
#     Les línies incorrectes s'avisen i se salten
def llegir_numeros(nom_fitxer):
    numeros = []

    try:
        with open(nom_fitxer, "r") as fitxer:
            for linia in fitxer:
                linia = linia.strip()

                if linia != "":
                    parts = linia.split(";")

                    if len(parts) != 3:
                        print("AVÍS: línia incorrecta a", nom_fitxer, "->", linia)
                    else:
                        try:
                            lectura = [float(parts[0]), float(parts[1]), int(parts[2])]
                            numeros.append(lectura)
                        except ValueError:
                            print("AVÍS: línia incorrecta a", nom_fitxer, "->", linia)
    except FileNotFoundError:
        print("AVÍS: el fitxer", nom_fitxer, "no existeix.")
        return []

    return numeros


# 13. Dona a cada sensor la lectura numeros[posicio] i suma 1 a posicio.
#     Si arriba al final de la llista, torna a 0. Retorna la nova posició
def assignar_lectures(sensors, numeros, posicio):
    for sensor in sensors:
        lectura = numeros[posicio]
        sensor.actualitzar(lectura[0], lectura[1], lectura[2])
        posicio = posicio + 1

        if posicio >= len(numeros):
            posicio = 0

    return posicio


# Funcions 14-18: Gerard Fernández

# Cada entrada de l'historial és un diccionari com aquest:
#   {
#       "ronda": 1,
#       "entorn": "Oficines",
#       "sensor": "S1",
#       "temperatura": 27.3,
#       "humitat": 45.0,
#       "bateria": 80,
#       "avisos": ["temperatura alta"],
#   }
# Avisos possibles: "temperatura baixa", "temperatura alta",
# "humitat baixa", "humitat alta" i "bateria baixa". Llista buida si no n'hi ha cap.


# 14. Mostra el sensor i comprova temperatura i humitat amb comprovar_valor
#     (funció 5). Retorna la llista d'avisos del sensor
def analitzar_sensor(sensor, entorn):
    sensor.mostrar()
    avisos = []

    estat_temperatura = comprovar_valor(
        sensor.temperatura,
        entorn["temperatura_minima"],
        entorn["temperatura_maxima"]
    )

    estat_humitat = comprovar_valor(
        sensor.humitat,
        entorn["humitat_minima"],
        entorn["humitat_maxima"]
    )

    if estat_temperatura == "baix":
        avisos.append("temperatura baixa")
    elif estat_temperatura == "alt":
        avisos.append("temperatura alta")

    if estat_humitat == "baix":
        avisos.append("humitat baixa")
    elif estat_humitat == "alt":
        avisos.append("humitat alta")

    # Funció 20: avís de bateria baixa
    if bateria_baixa(sensor):
        avisos.append("bateria baixa")

    if avisos:
        for avis in avisos:
            print("    AVÍS:", avis)
    else:
        print("    Tots els valors són correctes.")

    return avisos


# 15. Analitza tots els sensors i els afegeix a l'historial.
#     Retorna el total d'avisos de la ronda
def fer_ronda(sensors, entorn, historial, numero_ronda):
    total_avisos = 0

    print()
    print("=== Ronda", numero_ronda, "-", entorn["nom"], "===")

    for sensor in sensors:
        avisos = analitzar_sensor(sensor, entorn)
        afegir_a_historial(
            historial,
            numero_ronda,
            entorn,
            sensor,
            avisos
        )
        total_avisos += len(avisos)

    print("Total d'avisos:", total_avisos)
    return total_avisos


# 16. Crea el diccionari d'una entrada i l'afegeix a l'historial. No retorna res
def afegir_a_historial(historial, numero_ronda, entorn, sensor, avisos):
    entrada = {
        "ronda": numero_ronda,
        "entorn": entorn["nom"],
        "sensor": sensor.identificador,
        "temperatura": sensor.temperatura,
        "humitat": sensor.humitat,
        "bateria": sensor.bateria,
        "avisos": avisos.copy()
    }

    historial.append(entrada)


# 17. Mostra l'historial o "L'historial és buit.". No retorna res
def mostrar_historial(historial):
    if not historial:
        print("L'historial és buit.")
        return

    print()
    print("=== Historial ===")

    for entrada in historial:
        avisos = " | ".join(entrada["avisos"])

        if avisos == "":
            avisos = "Cap"

        print(
            "Ronda", entrada["ronda"],
            "|", entrada["entorn"],
            "| Sensor", entrada["sensor"],
            "|", entrada["temperatura"], "°C",
            "|", entrada["humitat"], "%",
            "| bateria", entrada["bateria"], "%",
            "| Avisos:", avisos
        )


# 18. Escriu una línia per entrada: "1;Oficines;S1;27.3;45.0;80;temperatura alta".
#     Els avisos van units amb " | ".
#     Retorna True si s'ha desat i False si no s'ha pogut escriure el fitxer
def guardar_historial(historial, nom_fitxer):
    try:
        with open(nom_fitxer, "w") as fitxer:
            for entrada in historial:
                avisos = " | ".join(entrada["avisos"])

                linia = (
                    str(entrada["ronda"]) + ";"
                    + entrada["entorn"] + ";"
                    + entrada["sensor"] + ";"
                    + str(entrada["temperatura"]) + ";"
                    + str(entrada["humitat"]) + ";"
                    + str(entrada["bateria"]) + ";"
                    + avisos + "\n"
                )

                fitxer.write(linia)
    except OSError:
        print("ERROR: no s'ha pogut escriure a", nom_fitxer)
        return False

    return True



# Funció 19: Eduard Muñoz

# 19. Llegeix historial.txt i retorna la llista d'entrades, amb el mateix
#     format que afegir_a_historial (funció 16).
#     Si el fitxer no existeix retorna []. Les línies incorrectes se salten.
def llegir_historial(nom_fitxer):
    historial = []

    try:
        with open(nom_fitxer, "r") as fitxer:
            for linia in fitxer:
                linia = linia.replace("\n", "")
                parts = linia.split(";")

                if len(parts) != 7:
                    if linia != "":
                        print("AVÍS: línia incorrecta a", nom_fitxer, "->", linia)
                else:
                    try:
                        if parts[6] == "":
                            avisos = []
                        else:
                            avisos = parts[6].split(" | ")

                        entrada = {
                            "ronda": int(parts[0]),
                            "entorn": parts[1],
                            "sensor": parts[2],
                            "temperatura": float(parts[3]),
                            "humitat": float(parts[4]),
                            "bateria": int(parts[5]),
                            "avisos": avisos,
                        }
                        historial.append(entrada)
                    except ValueError:
                        print("AVÍS: línia incorrecta a", nom_fitxer, "->", linia)
    except FileNotFoundError:
        return []

    return historial


# Funcions 20-24: Eduard Muñoz

# 20. Retorna True si la bateria del sensor és més baixa que BATERIA_MINIMA.
#     Fa servir comprovar_valor (funció 5). La bateria mai pot passar de 100
def bateria_baixa(sensor):
    estat = comprovar_valor(sensor.bateria, BATERIA_MINIMA, 100)

    if estat == "baix":
        return True
    else:
        return False


# 21. Retorna una llista nova només amb les entrades que tenen algun avís
def filtrar_amb_avisos(historial):
    amb_avisos = []

    for entrada in historial:
        if entrada["avisos"] != []:
            amb_avisos.append(entrada)

    return amb_avisos


# 22. Calcula la mitjana, el màxim i el mínim de temperatura i humitat.
#     Retorna un diccionari amb els sis valors. Si l'historial és buit retorna {}
def calcular_estadistiques(historial):
    if historial == []:
        return {}

    suma_temperatura = 0
    suma_humitat = 0
    temperatura_maxima = historial[0]["temperatura"]
    temperatura_minima = historial[0]["temperatura"]
    humitat_maxima = historial[0]["humitat"]
    humitat_minima = historial[0]["humitat"]

    for entrada in historial:
        suma_temperatura = suma_temperatura + entrada["temperatura"]
        suma_humitat = suma_humitat + entrada["humitat"]

        if entrada["temperatura"] > temperatura_maxima:
            temperatura_maxima = entrada["temperatura"]
        if entrada["temperatura"] < temperatura_minima:
            temperatura_minima = entrada["temperatura"]
        if entrada["humitat"] > humitat_maxima:
            humitat_maxima = entrada["humitat"]
        if entrada["humitat"] < humitat_minima:
            humitat_minima = entrada["humitat"]

    estadistiques = {
        "temperatura_mitjana": round(suma_temperatura / len(historial), 1),
        "temperatura_maxima": temperatura_maxima,
        "temperatura_minima": temperatura_minima,
        "humitat_mitjana": round(suma_humitat / len(historial), 1),
        "humitat_maxima": humitat_maxima,
        "humitat_minima": humitat_minima,
    }
    return estadistiques


# 23. Mostra les estadístiques de la funció 22. No retorna res
def mostrar_estadistiques(historial):
    estadistiques = calcular_estadistiques(historial)

    if estadistiques == {}:
        print("Encara no hi ha lectures per fer estadístiques.")
    else:
        print()
        print("=== Estadístiques de", len(historial), "lectures ===")
        print("  Temperatura -> mitjana", estadistiques["temperatura_mitjana"], "°C | màxima",
              estadistiques["temperatura_maxima"], "°C | mínima", estadistiques["temperatura_minima"], "°C")
        print("  Humitat -> mitjana", estadistiques["humitat_mitjana"], "% | màxima",
              estadistiques["humitat_maxima"], "% | mínima", estadistiques["humitat_minima"], "%")


# 24. Pregunta si es vol desar abans de sortir. Retorna "s" o "n"
def preguntar_desar():
    print()
    print("Tens rondes sense desar. Vols desar-les abans de sortir? (s/n)")
    resposta = llegir_opcio(["s", "n"])
    return resposta
