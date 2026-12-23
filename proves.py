# SmartIoT - proves de les funcions que no demanen dades a l'usuari

import funcions
import os
import tempfile

# P1. comprovar_valor (Eduard Muñoz)
def provar_comprovar_valor():
    assert funcions.comprovar_valor(19.9, 20, 26) == "baix"
    assert funcions.comprovar_valor(20, 20, 26) == "correcte"
    assert funcions.comprovar_valor(26, 20, 26) == "correcte"
    assert funcions.comprovar_valor(26.1, 20, 26) == "alt"
    print("P1 correcta")


# P2. provar_sensor (Arnau Recio)
def provar_sensor():
    sensor = funcions.Sensor("S1")
    assert sensor.identificador == "S1"
    assert sensor.temperatura == 0.0
    assert sensor.humitat == 0.0
    assert sensor.bateria == 0

    sensor.actualitzar(22.5, 45.0, 90)
    assert sensor.temperatura == 22.5
    assert sensor.humitat == 45.0
    assert sensor.bateria == 90

    sensors = funcions.crear_sensors(funcions.SENSORS)
    assert len(sensors) == 3
    assert sensors[0].identificador == "S1"
    print("P2 correcta")


# P3. provar_llegir_numeros (Arnau Recio)
def provar_llegir_numeros():
    funcions.generar_fitxer_numeros("prova.txt", 10)
    numeros = funcions.llegir_numeros("prova.txt")
    assert len(numeros) == 10

    for lectura in numeros:
        assert 16 <= lectura[0] <= 29
        assert 25 <= lectura[1] <= 65
        assert 0 <= lectura[2] <= 100

    assert funcions.llegir_numeros("no_existeix.txt") == []

    # Les línies mal escrites se salten i la resta es llegeix
    with open("prova.txt", "w") as fitxer:
        fitxer.write("22.5;45.0;90\nabc;50;40\n20;45\n19.0;30.5;10\n")
    numeros = funcions.llegir_numeros("prova.txt")
    assert numeros == [[22.5, 45.0, 90], [19.0, 30.5, 10]]
    os.remove("prova.txt")
    print("P3 correcta")


# P4. provar_analitzar_sensor (Gerard Fernández)
def provar_analitzar_sensor():
    sensor = funcions.Sensor("S1")
    sensor.actualitzar(19.0, 65.0, 80)

    avisos = funcions.analitzar_sensor(sensor, funcions.OFICINES)
    assert avisos == ["temperatura baixa", "humitat alta"]

    sensor.actualitzar(22.0, 45.0, 90)
    avisos = funcions.analitzar_sensor(sensor, funcions.OFICINES)
    assert avisos == []

    print("P4 correcta")
# P5. provar_historial (Gerard Fernández)
def provar_historial():
    sensors = [
        funcions.Sensor("S1"),
        funcions.Sensor("S2")
    ]
    sensors[0].actualitzar(19.0, 65.0, 80)
    sensors[1].actualitzar(22.0, 45.0, 90)

    historial = []
    total_avisos = funcions.fer_ronda(
        sensors,
        funcions.OFICINES,
        historial,
        1
    )

    assert total_avisos == 2
    assert len(historial) == 2
    assert historial[0]["sensor"] == "S1"
    assert historial[0]["avisos"] == [
        "temperatura baixa",
        "humitat alta"
    ]
    assert historial[1]["sensor"] == "S2"
    assert historial[1]["avisos"] == []

    # Desa l'historial en un fitxer temporal i comprova'n el contingut
    fitxer_temporal = tempfile.NamedTemporaryFile(delete=False)
    nom_fitxer = fitxer_temporal.name
    fitxer_temporal.close()

    try:
        assert funcions.guardar_historial(historial, nom_fitxer) == True
        assert funcions.llegir_historial(nom_fitxer) == historial

        with open(nom_fitxer, "r") as fitxer:
            linies = fitxer.read().splitlines()

        assert len(linies) == 2
        assert linies[0] == (
            "1;Oficines;S1;19.0;65.0;80;"
            "temperatura baixa | humitat alta"
        )
        assert linies[1] == "1;Oficines;S2;22.0;45.0;90;"

    finally:
        os.remove(nom_fitxer)

    # Si no es pot escriure el fitxer, retorna False i no s'atura
    assert funcions.guardar_historial(historial, "carpeta_que_no_existeix/historial.txt") == False

    print("P5 correcta")

# P6. Funcions 20-22 (Eduard Muñoz)
def provar_funcions_noves():
    sensor = funcions.Sensor("S1")
    sensor.actualitzar(22.0, 45.0, 19)
    assert funcions.bateria_baixa(sensor) == True
    assert funcions.analitzar_sensor(sensor, funcions.OFICINES) == ["bateria baixa"]
    sensor.actualitzar(22.0, 45.0, 20)
    assert funcions.bateria_baixa(sensor) == False

    historial = [
        {"ronda": 1, "entorn": "Oficines", "sensor": "S1", "temperatura": 19.0,
         "humitat": 65.0, "bateria": 80, "avisos": ["temperatura baixa", "humitat alta"]},
        {"ronda": 1, "entorn": "Oficines", "sensor": "S2", "temperatura": 23.0,
         "humitat": 45.0, "bateria": 90, "avisos": []},
    ]
    amb_avisos = funcions.filtrar_amb_avisos(historial)
    assert len(amb_avisos) == 1
    assert amb_avisos[0]["sensor"] == "S1"
    assert funcions.filtrar_amb_avisos([]) == []

    estadistiques = funcions.calcular_estadistiques(historial)
    assert estadistiques["temperatura_mitjana"] == 21.0
    assert estadistiques["temperatura_maxima"] == 23.0
    assert estadistiques["temperatura_minima"] == 19.0
    assert estadistiques["humitat_mitjana"] == 55.0
    assert estadistiques["humitat_maxima"] == 65.0
    assert estadistiques["humitat_minima"] == 45.0
    assert funcions.calcular_estadistiques([]) == {}
    print("P6 correcta")


provar_comprovar_valor()
provar_sensor()
provar_llegir_numeros()
provar_analitzar_sensor()
provar_historial()
provar_funcions_noves()
