# SmartIoT - versió gràfica del programa (tkinter)
# Fa el mateix que main.py, però amb finestres i botons en lloc del menú
# de text. Reutilitza les funcions de funcions.py sense canviar-les.

import tkinter
from tkinter import ttk
from tkinter import messagebox

import funcions

# Colors de la interfície
COLOR_FONS = "#f4f6f8"
COLOR_CAPCALERA = "#1f3b57"
COLOR_CORRECTE = "#d8f0dc"
COLOR_AVIS = "#f8d7d7"
COLOR_BUIT = "#ffffff"

# Dades que comparteixen totes les funcions de la finestra.
# Són les mateixes variables que hi ha dins de main() a main.py
estat = {
    "entorn": {},
    "historial": [],
    "numeros": [],
    "sensors": [],
    "posicio": 0,
    "numero_ronda": 0,
    "desat": True,
}

# Elements de la finestra que es canvien després de crear-los
elements = {
    "targetes": [],
    "taula": None,
    "titol_taula": None,
    "missatge": None,
}


# Prepara les dades igual que el principi de main()
def preparar_dades(entorn):
    estat["entorn"] = entorn
    estat["historial"] = funcions.llegir_historial(funcions.FITXER_HISTORIAL)

    numero_ronda = 0
    for entrada in estat["historial"]:
        if entrada["ronda"] > numero_ronda:
            numero_ronda = entrada["ronda"]
    estat["numero_ronda"] = numero_ronda

    numeros = funcions.llegir_numeros(funcions.FITXER_NUMEROS)
    if numeros == []:
        funcions.generar_fitxer_numeros(funcions.FITXER_NUMEROS, funcions.QUANTITAT_LECTURES)
        numeros = funcions.llegir_numeros(funcions.FITXER_NUMEROS)
    estat["numeros"] = numeros

    estat["sensors"] = funcions.crear_sensors(funcions.SENSORS)
    estat["posicio"] = len(estat["historial"]) % len(numeros)
    estat["desat"] = True


# Escriu un missatge a la barra de baix de la finestra
def mostrar_missatge(text):
    elements["missatge"].config(text=text)


# Pantalla 1: triar l'entorn
def crear_pantalla_entorn(finestra):
    marc = tkinter.Frame(finestra, bg=COLOR_FONS)
    marc.pack(expand=True)

    titol = tkinter.Label(marc, text="SmartIoT", font=("Arial", 28, "bold"),
                          bg=COLOR_FONS, fg=COLOR_CAPCALERA)
    titol.pack(pady=10)
    pregunta = tkinter.Label(marc, text="Tria l'entorn que vols monitoritzar",
                             font=("Arial", 13), bg=COLOR_FONS)
    pregunta.pack(pady=10)

    def triar_oficines():
        marc.destroy()
        comencar(finestra, funcions.OFICINES)

    def triar_servidors():
        marc.destroy()
        comencar(finestra, funcions.SALA_SERVIDORS)

    boto_oficines = tkinter.Button(marc, text="Oficines", width=22, height=2,
                                   font=("Arial", 12), command=triar_oficines)
    boto_oficines.pack(pady=5)
    boto_servidors = tkinter.Button(marc, text="Sala de servidors", width=22, height=2,
                                    font=("Arial", 12), command=triar_servidors)
    boto_servidors.pack(pady=5)


# Prepara les dades i crea la pantalla principal
def comencar(finestra, entorn):
    preparar_dades(entorn)
    crear_pantalla_principal(finestra)

    if estat["historial"] == []:
        mostrar_missatge("No hi ha historial anterior. Es comença de zero.")
    else:
        mostrar_missatge("S'ha carregat l'historial anterior: " + str(len(estat["historial"]))
                         + " lectures. Última ronda: " + str(estat["numero_ronda"]))
    omplir_taula(estat["historial"], "Historial")


# Pantalla 2: sensors, botons i historial
def crear_pantalla_principal(finestra):
    entorn = estat["entorn"]

    # Capçalera amb l'entorn i els seus límits
    capcalera = tkinter.Frame(finestra, bg=COLOR_CAPCALERA)
    capcalera.pack(fill="x")
    nom = tkinter.Label(capcalera, text="SmartIoT - " + entorn["nom"], font=("Arial", 16, "bold"),
                        bg=COLOR_CAPCALERA, fg="white")
    nom.pack(side="left", padx=15, pady=10)
    limits = ("Temperatura " + str(entorn["temperatura_minima"]) + " - " + str(entorn["temperatura_maxima"])
              + " °C   |   Humitat " + str(entorn["humitat_minima"]) + " - " + str(entorn["humitat_maxima"])
              + " %   |   Bateria mínima " + str(funcions.BATERIA_MINIMA) + " %")
    text_limits = tkinter.Label(capcalera, text=limits, font=("Arial", 10),
                                bg=COLOR_CAPCALERA, fg="white")
    text_limits.pack(side="right", padx=15)

    # Una targeta per sensor
    fila_sensors = tkinter.Frame(finestra, bg=COLOR_FONS)
    fila_sensors.pack(fill="x", padx=10, pady=10)
    elements["targetes"] = []
    for sensor in estat["sensors"]:
        targeta = tkinter.Label(fila_sensors, text="Sensor " + sensor.identificador + "\n\nSense lectures",
                                font=("Arial", 11), width=28, height=7, bg=COLOR_BUIT,
                                relief="groove", justify="left", anchor="w",
                                padx=10, wraplength=250)
        targeta.pack(side="left", expand=True, padx=5)
        elements["targetes"].append(targeta)

    # Botons del menú (les opcions 1 a 6 de main.py)
    fila_botons = tkinter.Frame(finestra, bg=COLOR_FONS)
    fila_botons.pack(fill="x", padx=10)
    botons = [
        ["Fer una ronda", fer_ronda],
        ["Historial", veure_historial],
        ["Només avisos", veure_avisos],
        ["Estadístiques", veure_estadistiques],
        ["Desar", desar],
    ]
    for boto in botons:
        nou = tkinter.Button(fila_botons, text=boto[0], width=12, command=boto[1])
        nou.pack(side="left", padx=4)

    def sortir_finestra():
        sortir(finestra)

    boto_sortir = tkinter.Button(fila_botons, text="Sortir", width=10, command=sortir_finestra)
    boto_sortir.pack(side="right", padx=4)

    # Taula amb l'historial
    elements["titol_taula"] = tkinter.Label(finestra, text="Historial", font=("Arial", 12, "bold"),
                                            bg=COLOR_FONS, anchor="w")
    elements["titol_taula"].pack(fill="x", padx=15, pady=(12, 2))

    columnes = ["ronda", "sensor", "temperatura", "humitat", "bateria", "avisos"]
    taula = ttk.Treeview(finestra, columns=columnes, show="headings", height=12)
    taula.heading("ronda", text="Ronda")
    taula.heading("sensor", text="Sensor")
    taula.heading("temperatura", text="Temperatura (°C)")
    taula.heading("humitat", text="Humitat (%)")
    taula.heading("bateria", text="Bateria (%)")
    taula.heading("avisos", text="Avisos")
    taula.column("ronda", width=60, anchor="center")
    taula.column("sensor", width=60, anchor="center")
    taula.column("temperatura", width=120, anchor="center")
    taula.column("humitat", width=100, anchor="center")
    taula.column("bateria", width=90, anchor="center")
    taula.column("avisos", width=330)
    taula.tag_configure("avis", background=COLOR_AVIS)
    taula.pack(fill="both", expand=True, padx=15, pady=(0, 5))
    elements["taula"] = taula

    # Barra de missatges
    elements["missatge"] = tkinter.Label(finestra, text="", anchor="w", bg="#e3e7eb", padx=10)
    elements["missatge"].pack(fill="x", side="bottom")

    finestra.protocol("WM_DELETE_WINDOW", sortir_finestra)


# Esborra la taula i hi posa les entrades de la llista
def omplir_taula(llista, titol):
    taula = elements["taula"]
    for fila in taula.get_children():
        taula.delete(fila)

    for entrada in llista:
        avisos = " | ".join(entrada["avisos"])
        if avisos == "":
            avisos = "Cap"
            etiqueta = ""
        else:
            etiqueta = "avis"
        valors = [entrada["ronda"], entrada["sensor"], entrada["temperatura"],
                  entrada["humitat"], entrada["bateria"], avisos]
        taula.insert("", "end", values=valors, tags=[etiqueta])

    elements["titol_taula"].config(text=titol + " (" + str(len(llista)) + " lectures)")
    taula.yview_moveto(1)


# Opció 1: fer una ronda (funcions 13 i 15)
def fer_ronda():
    estat["numero_ronda"] = estat["numero_ronda"] + 1
    estat["posicio"] = funcions.assignar_lectures(estat["sensors"], estat["numeros"], estat["posicio"])
    total_avisos = funcions.fer_ronda(estat["sensors"], estat["entorn"], estat["historial"],
                                      estat["numero_ronda"])
    estat["desat"] = False

    # Les últimes entrades de l'historial són les d'aquesta ronda
    quantitat = len(estat["sensors"])
    ronda = estat["historial"][len(estat["historial"]) - quantitat:]
    for i in range(quantitat):
        actualitzar_targeta(elements["targetes"][i], ronda[i])

    omplir_taula(estat["historial"], "Historial")
    mostrar_missatge("Ronda " + str(estat["numero_ronda"]) + " feta. Total d'avisos: " + str(total_avisos))


# Canvia el text i el color de la targeta d'un sensor
def actualitzar_targeta(targeta, entrada):
    text = ("Sensor " + entrada["sensor"] + "\n\n"
            + "Temperatura: " + str(entrada["temperatura"]) + " °C\n"
            + "Humitat: " + str(entrada["humitat"]) + " %\n"
            + "Bateria: " + str(entrada["bateria"]) + " %\n")
    if entrada["avisos"] == []:
        text = text + "Tot correcte"
        targeta.config(text=text, bg=COLOR_CORRECTE)
    else:
        text = text + "AVÍS: " + ", ".join(entrada["avisos"])
        targeta.config(text=text, bg=COLOR_AVIS)


# Opció 2: tot l'historial
def veure_historial():
    omplir_taula(estat["historial"], "Historial")
    if estat["historial"] == []:
        mostrar_missatge("L'historial és buit.")


# Opció 3: només les lectures amb avisos (funció 21)
def veure_avisos():
    amb_avisos = funcions.filtrar_amb_avisos(estat["historial"])
    omplir_taula(amb_avisos, "Lectures amb avisos")
    if amb_avisos == []:
        mostrar_missatge("No hi ha cap lectura amb avisos.")


# Opció 4: estadístiques (funció 22) en una finestra a part
def veure_estadistiques():
    estadistiques = funcions.calcular_estadistiques(estat["historial"])
    if estadistiques == {}:
        messagebox.showinfo("Estadístiques", "Encara no hi ha lectures per fer estadístiques.")
    else:
        text = ("Estadístiques de " + str(len(estat["historial"])) + " lectures\n\n"
                + "Temperatura\n"
                + "  Mitjana: " + str(estadistiques["temperatura_mitjana"]) + " °C\n"
                + "  Màxima: " + str(estadistiques["temperatura_maxima"]) + " °C\n"
                + "  Mínima: " + str(estadistiques["temperatura_minima"]) + " °C\n\n"
                + "Humitat\n"
                + "  Mitjana: " + str(estadistiques["humitat_mitjana"]) + " %\n"
                + "  Màxima: " + str(estadistiques["humitat_maxima"]) + " %\n"
                + "  Mínima: " + str(estadistiques["humitat_minima"]) + " %")
        messagebox.showinfo("Estadístiques", text)


# Opció 5: desar (funció 18)
def desar():
    if estat["historial"] == []:
        mostrar_missatge("No hi ha cap ronda per desar.")
    else:
        funcions.guardar_historial(estat["historial"], funcions.FITXER_HISTORIAL)
        estat["desat"] = True
        mostrar_missatge("S'han desat " + str(len(estat["historial"])) + " lectures a "
                         + funcions.FITXER_HISTORIAL)


# Opció 6: sortir. Si hi ha rondes sense desar, ho pregunta (com la funció 24)
def sortir(finestra):
    if estat["desat"] == False:
        resposta = messagebox.askyesnocancel("Sortir", "Tens rondes sense desar. Vols desar-les abans de sortir?")
        if resposta == None:
            return
        if resposta == True:
            desar()
    finestra.destroy()


def main():
    finestra = tkinter.Tk()
    finestra.title("SmartIoT")
    finestra.geometry("900x620")
    finestra.configure(bg=COLOR_FONS)
    crear_pantalla_entorn(finestra)
    finestra.mainloop()


main()
