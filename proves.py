# SmartIoT - proves de les funcions que no demanen dades a l'usuari

import funcions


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
    print("P3 correcta")


# P4. provar_analitzar_sensor (Gerard Fernández)
# P5. provar_historial (Gerard Fernández)


provar_comprovar_valor()
provar_sensor()
provar_llegir_numeros()
