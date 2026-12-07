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
# P3. provar_llegir_numeros (Arnau Recio)
# P4. provar_analitzar_sensor (Gerard Fernández)
# P5. provar_historial (Gerard Fernández)


provar_comprovar_valor()
