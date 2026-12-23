# SmartIoT - versió gràfica del programa (tkinter)
# Fa el mateix que main.py, però amb finestres i botons en lloc del menú
# de text. Reutilitza les funcions de funcions.py sense canviar-les.

import os
import tkinter
from tkinter import ttk
from tkinter import messagebox

import funcions

# Colors de la interfície (tema fosc)
COLOR_FONS = "#111827"
COLOR_TARGETA = "#1f2937"
COLOR_TEXT = "#e5e7eb"
COLOR_SUAU = "#9ca3af"
COLOR_CORRECTE = "#22c55e"
COLOR_AVIS = "#ef4444"
COLOR_DESTACAT = "#38bdf8"
COLOR_BOTO = "#374151"
COLOR_FRANJA = "#16352a"
COLOR_LINIA = "#2b3544"

# Un color per sensor al gràfic
COLORS_SENSORS = {
    "S1": "#38bdf8",
    "S2": "#a78bfa",
    "S3": "#fbbf24",
}

# Quantes rondes es veuen al gràfic com a màxim
RONDES_GRAFIC = 10

# Escala vertical del gràfic per a cada magnitud
ESCALA_GRAFIC = {
    "temperatura": {"minim": 14, "maxim": 30, "pas": 4},
    "humitat": {"minim": 20, "maxim": 70, "pas": 10},
}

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
    "grafic": "temperatura",
}

# Elements de la finestra que es canvien després de crear-los
elements = {
    "finestra": None,
    "subtitol": None,
    "targetes": [],
    "titol_grafic": None,
    "grafic": None,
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

    # Cada ronda gasta una lectura per sensor
    estat["sensors"] = funcions.crear_sensors(funcions.SENSORS)
    estat["posicio"] = (numero_ronda * len(estat["sensors"])) % len(numeros)
    estat["desat"] = True


# Crea un botó pla amb els colors del tema
def crear_boto(pare, text, funcio, destacat):
    if destacat:
        boto = tkinter.Button(pare, text=text, command=funcio, bg=COLOR_DESTACAT, fg=COLOR_FONS,
                              font=("Arial", 10, "bold"), activebackground="#7dd3fc")
    else:
        boto = tkinter.Button(pare, text=text, command=funcio, bg=COLOR_TARGETA, fg=COLOR_TEXT,
                              font=("Arial", 10), activebackground=COLOR_BOTO,
                              activeforeground=COLOR_TEXT)
    boto.config(relief="flat", bd=0, highlightthickness=0, padx=12, pady=5, cursor="hand2")
    return boto


# Escriu un missatge a la barra de baix de la finestra
def mostrar_missatge(text):
    elements["missatge"].config(text=text)


# Pantalla 1: triar l'entorn
def crear_pantalla_entorn():
    finestra = elements["finestra"]
    marc = tkinter.Frame(finestra, bg=COLOR_FONS)
    marc.pack(expand=True)

    titol = tkinter.Label(marc, text="SmartIoT", font=("Arial", 32, "bold"),
                          bg=COLOR_FONS, fg=COLOR_DESTACAT)
    titol.pack(pady=(0, 5))
    pregunta = tkinter.Label(marc, text="Tria l'entorn que vols monitoritzar",
                             font=("Arial", 13), bg=COLOR_FONS, fg=COLOR_SUAU)
    pregunta.pack(pady=(0, 20))

    def triar_oficines():
        marc.destroy()
        comencar(funcions.OFICINES)

    def triar_servidors():
        marc.destroy()
        comencar(funcions.SALA_SERVIDORS)

    boto_oficines = crear_boto(marc, "Oficines", triar_oficines, True)
    boto_oficines.config(width=22, pady=10, font=("Arial", 12, "bold"))
    boto_oficines.pack(pady=5)
    boto_servidors = crear_boto(marc, "Sala de servidors", triar_servidors, True)
    boto_servidors.config(width=22, pady=10, font=("Arial", 12, "bold"))
    boto_servidors.pack(pady=5)


# Prepara les dades i crea la pantalla principal
def comencar(entorn):
    preparar_dades(entorn)
    crear_pantalla_principal()
    actualitzar_pantalla()

    if estat["historial"] == []:
        mostrar_missatge("No hi ha historial anterior. Es comença de zero.")
    else:
        mostrar_missatge("S'ha carregat l'historial anterior: " + str(len(estat["historial"]))
                         + " lectures. Última ronda: " + str(estat["numero_ronda"]))


# Pantalla 2: capçalera amb botons, targetes dels sensors i gràfic
def crear_pantalla_principal():
    finestra = elements["finestra"]
    entorn = estat["entorn"]

    # Capçalera: títol, entorn i botons del menú (opcions 1 a 6 de main.py)
    capcalera = tkinter.Frame(finestra, bg=COLOR_FONS)
    capcalera.pack(fill="x", padx=20, pady=(16, 4))
    titol = tkinter.Label(capcalera, text="SmartIoT", font=("Arial", 20, "bold"),
                          bg=COLOR_FONS, fg=COLOR_DESTACAT)
    titol.pack(side="left")
    elements["subtitol"] = tkinter.Label(capcalera, text="", font=("Arial", 13),
                                         bg=COLOR_FONS, fg=COLOR_SUAU)
    elements["subtitol"].pack(side="left", padx=10, pady=(6, 0))

    # Els botons es col·loquen de dreta a esquerra
    botons = [
        ["Sortir", sortir],
        ["Desar", desar],
        ["Estadístiques", veure_estadistiques],
        ["Només avisos", veure_avisos],
        ["Historial", veure_historial],
    ]
    for dades_boto in botons:
        boto = crear_boto(capcalera, dades_boto[0], dades_boto[1], False)
        boto.pack(side="right", padx=3)
    boto_ronda = crear_boto(capcalera, "▶  Fer una ronda", fer_ronda, True)
    boto_ronda.pack(side="right", padx=10)

    # Límits de l'entorn
    limits = ("Límits: temperatura " + str(entorn["temperatura_minima"]) + " - "
              + str(entorn["temperatura_maxima"]) + " °C  ·  humitat "
              + str(entorn["humitat_minima"]) + " - " + str(entorn["humitat_maxima"])
              + " %  ·  bateria mínima " + str(funcions.BATERIA_MINIMA) + " %")
    text_limits = tkinter.Label(finestra, text=limits, font=("Arial", 10),
                                bg=COLOR_FONS, fg=COLOR_SUAU, anchor="w")
    text_limits.pack(fill="x", padx=20)

    # Una targeta per sensor
    fila = tkinter.Frame(finestra, bg=COLOR_FONS)
    fila.pack(fill="x", padx=14, pady=8)
    elements["targetes"] = []
    for sensor in estat["sensors"]:
        targeta = crear_targeta(fila, sensor.identificador)
        elements["targetes"].append(targeta)

    # Gràfic, amb dos botons per triar temperatura o humitat
    marc_grafic = tkinter.Frame(finestra, bg=COLOR_TARGETA, padx=14, pady=10)
    marc_grafic.pack(fill="both", expand=True, padx=20, pady=(6, 10))
    capcalera_grafic = tkinter.Frame(marc_grafic, bg=COLOR_TARGETA)
    capcalera_grafic.pack(fill="x")
    elements["titol_grafic"] = tkinter.Label(capcalera_grafic, text="", font=("Arial", 12, "bold"),
                                             bg=COLOR_TARGETA, fg=COLOR_TEXT)
    elements["titol_grafic"].pack(side="left")

    boto_humitat = crear_boto(capcalera_grafic, "Humitat", grafic_humitat, False)
    boto_humitat.config(bg=COLOR_BOTO)
    boto_humitat.pack(side="right", padx=3)
    boto_temperatura = crear_boto(capcalera_grafic, "Temperatura", grafic_temperatura, False)
    boto_temperatura.config(bg=COLOR_BOTO)
    boto_temperatura.pack(side="right", padx=3)

    elements["grafic"] = tkinter.Canvas(marc_grafic, bg=COLOR_TARGETA, highlightthickness=0)
    elements["grafic"].pack(fill="both", expand=True, pady=(6, 0))

    # Quan la finestra canvia de mida, es torna a dibuixar el gràfic
    def redibuixar(event):
        dibuixar_grafic()

    elements["grafic"].bind("<Configure>", redibuixar)

    # Barra de missatges
    elements["missatge"] = tkinter.Label(finestra, text="", font=("Arial", 10), anchor="w",
                                         bg=COLOR_TARGETA, fg=COLOR_SUAU, padx=20, pady=6)
    elements["missatge"].pack(fill="x", side="bottom")

    # Tancar amb la X fa el mateix que el botó Sortir
    finestra.protocol("WM_DELETE_WINDOW", sortir)


# Crea la targeta d'un sensor. Retorna un diccionari amb les seves etiquetes
def crear_targeta(pare, identificador):
    marc = tkinter.Frame(pare, bg=COLOR_TARGETA, padx=16, pady=12)
    marc.pack(side="left", expand=True, fill="both", padx=6)

    capcalera = tkinter.Frame(marc, bg=COLOR_TARGETA)
    capcalera.pack(fill="x")
    nom = tkinter.Label(capcalera, text="Sensor " + identificador, font=("Arial", 12, "bold"),
                        bg=COLOR_TARGETA, fg=COLOR_TEXT)
    nom.pack(side="left")
    estat_sensor = tkinter.Label(capcalera, text="", font=("Arial", 10, "bold"),
                                 bg=COLOR_TARGETA, fg=COLOR_SUAU)
    estat_sensor.pack(side="right")

    temperatura = tkinter.Label(marc, text="-- °C", font=("Arial", 30, "bold"),
                                bg=COLOR_TARGETA, fg=COLOR_TEXT, anchor="w")
    temperatura.pack(fill="x", pady=(6, 0))
    humitat = tkinter.Label(marc, text="Humitat -- %", font=("Arial", 11),
                            bg=COLOR_TARGETA, fg=COLOR_SUAU, anchor="w")
    humitat.pack(fill="x")

    bateria = tkinter.Canvas(marc, width=200, height=26, bg=COLOR_TARGETA, highlightthickness=0)
    bateria.pack(anchor="w", pady=(8, 0))

    avisos = tkinter.Label(marc, text="Encara no hi ha lectures", font=("Arial", 9),
                           bg=COLOR_TARGETA, fg=COLOR_SUAU, anchor="w")
    avisos.pack(fill="x", pady=(6, 0))

    targeta = {
        "estat": estat_sensor,
        "temperatura": temperatura,
        "humitat": humitat,
        "bateria": bateria,
        "avisos": avisos,
    }
    return targeta


# Posa a la targeta els valors d'una entrada de l'historial
def actualitzar_targeta(targeta, entrada):
    targeta["temperatura"].config(text=str(entrada["temperatura"]) + " °C")
    targeta["humitat"].config(text="Humitat " + str(entrada["humitat"]) + " %")

    if entrada["avisos"] == []:
        targeta["estat"].config(text="● Correcte", fg=COLOR_CORRECTE)
        targeta["avisos"].config(text="Tots els valors dins de rang", fg=COLOR_SUAU)
    else:
        targeta["estat"].config(text="● Avís", fg=COLOR_AVIS)
        targeta["avisos"].config(text=", ".join(entrada["avisos"]), fg=COLOR_AVIS)

    # Barra de bateria: 200 píxels són el 100 %
    llenc = targeta["bateria"]
    llenc.delete("all")
    llenc.create_text(0, 6, text="Bateria " + str(entrada["bateria"]) + " %", anchor="w",
                      fill=COLOR_SUAU, font=("Arial", 9))
    llenc.create_rectangle(0, 16, 200, 24, fill=COLOR_BOTO, outline="")
    if "bateria baixa" in entrada["avisos"]:
        color = COLOR_AVIS
    else:
        color = COLOR_CORRECTE
    llenc.create_rectangle(0, 16, 200 * entrada["bateria"] / 100, 24, fill=color, outline="")


# Actualitza el subtítol, les targetes i el gràfic amb l'última ronda
def actualitzar_pantalla():
    elements["subtitol"].config(text=estat["entorn"]["nom"] + "  ·  ronda " + str(estat["numero_ronda"]))

    # Última ronda feta en aquest entorn
    lectures = lectures_entorn()
    ultima_ronda = 0
    for entrada in lectures:
        if entrada["ronda"] > ultima_ronda:
            ultima_ronda = entrada["ronda"]

    # Cada targeta busca la lectura del seu sensor en aquesta ronda.
    # Si no la troba (línia perduda de l'historial), la targeta no canvia
    for i in range(len(estat["sensors"])):
        identificador = estat["sensors"][i].identificador
        for entrada in lectures:
            if entrada["ronda"] == ultima_ronda and entrada["sensor"] == identificador:
                actualitzar_targeta(elements["targetes"][i], entrada)

    dibuixar_grafic()


# Retorna només les entrades de l'historial de l'entorn triat.
# L'historial pot tenir lectures dels dos entorns i els límits són diferents
def lectures_entorn():
    lectures = []
    for entrada in estat["historial"]:
        if entrada["entorn"] == estat["entorn"]["nom"]:
            lectures.append(entrada)
    return lectures


# Botons del gràfic: canvien la magnitud i el tornen a dibuixar
def grafic_temperatura():
    estat["grafic"] = "temperatura"
    dibuixar_grafic()


def grafic_humitat():
    estat["grafic"] = "humitat"
    dibuixar_grafic()


# Dibuixa el gràfic de les últimes rondes per a la magnitud triada
def dibuixar_grafic():
    llenc = elements["grafic"]
    magnitud = estat["grafic"]
    escala = ESCALA_GRAFIC[magnitud]
    entorn = estat["entorn"]
    llenc.delete("all")

    if magnitud == "temperatura":
        elements["titol_grafic"].config(text="Temperatura per ronda (°C)")
    else:
        elements["titol_grafic"].config(text="Humitat per ronda (%)")

    # Mida del dibuix i marges
    llenc.update_idletasks()
    amplada = llenc.winfo_width()
    alcada = llenc.winfo_height()
    esquerra = 40
    dreta = amplada - 110
    dalt = 10
    baix = alcada - 30

    # Converteix un valor en la seva posició vertical (y) dins del dibuix
    def posicio_y(valor):
        proporcio = (valor - escala["minim"]) / (escala["maxim"] - escala["minim"])
        return baix - proporcio * (baix - dalt)

    # Franja verda: zona entre el mínim i el màxim de l'entorn
    minim = entorn[magnitud + "_minima"]
    maxim = entorn[magnitud + "_maxima"]
    llenc.create_rectangle(esquerra, posicio_y(maxim), dreta, posicio_y(minim),
                           fill=COLOR_FRANJA, outline="")
    llenc.create_text(dreta + 6, posicio_y(maxim), text="màx " + str(maxim), anchor="w",
                      fill=COLOR_SUAU, font=("Arial", 9))
    llenc.create_text(dreta + 6, posicio_y(minim), text="mín " + str(minim), anchor="w",
                      fill=COLOR_SUAU, font=("Arial", 9))

    # Línies horitzontals de l'escala
    valor = escala["minim"]
    while valor <= escala["maxim"]:
        llenc.create_line(esquerra, posicio_y(valor), dreta, posicio_y(valor), fill=COLOR_LINIA)
        llenc.create_text(esquerra - 6, posicio_y(valor), text=str(valor), anchor="e",
                          fill=COLOR_SUAU, font=("Arial", 9))
        valor = valor + escala["pas"]

    # Rondes d'aquest entorn, sense repetir i en ordre. Només les últimes RONDES_GRAFIC
    lectures_totes = lectures_entorn()
    rondes = []
    for entrada in lectures_totes:
        if entrada["ronda"] not in rondes:
            rondes.append(entrada["ronda"])
    rondes.sort()
    if len(rondes) > RONDES_GRAFIC:
        rondes = rondes[len(rondes) - RONDES_GRAFIC:]

    if rondes == []:
        llenc.create_text((esquerra + dreta) / 2, (dalt + baix) / 2, fill=COLOR_SUAU,
                          text="Prem «Fer una ronda» per veure el gràfic", font=("Arial", 12))
        return

    # Converteix un número de ronda en la seva posició horitzontal (x)
    def posicio_x(ronda):
        if len(rondes) == 1:
            return (esquerra + dreta) / 2
        proporcio = rondes.index(ronda) / (len(rondes) - 1)
        return esquerra + proporcio * (dreta - esquerra)

    for ronda in rondes:
        llenc.create_text(posicio_x(ronda), baix + 14, text="R" + str(ronda),
                          fill=COLOR_SUAU, font=("Arial", 9))

    # Una línia per sensor. Els punts amb algun avís es pinten de vermell
    numero_sensor = 0
    for identificador in funcions.SENSORS:
        color = COLORS_SENSORS[identificador]

        lectures = []
        for entrada in lectures_totes:
            if entrada["sensor"] == identificador and entrada["ronda"] in rondes:
                lectures.append(entrada)

        # create_line vol una llista de coordenades: x1, y1, x2, y2...
        punts = []
        for entrada in lectures:
            punts.append(posicio_x(entrada["ronda"]))
            punts.append(posicio_y(entrada[magnitud]))
        if len(lectures) >= 2:
            llenc.create_line(punts, fill=color, width=2)

        for entrada in lectures:
            x = posicio_x(entrada["ronda"])
            y = posicio_y(entrada[magnitud])
            if entrada["avisos"] == []:
                color_punt = color
            else:
                color_punt = COLOR_AVIS
            llenc.create_oval(x - 4, y - 4, x + 4, y + 4, fill=color_punt, outline=COLOR_TARGETA)

        # Llegenda a la dreta: un sensor a cada línia
        y_llegenda = dalt + 20 * numero_sensor
        llenc.create_text(dreta + 50, y_llegenda, text="● " + identificador, anchor="w",
                          fill=color, font=("Arial", 10, "bold"))
        numero_sensor = numero_sensor + 1


# Opció 1: fer una ronda (funcions 13 i 15)
def fer_ronda():
    estat["numero_ronda"] = estat["numero_ronda"] + 1
    estat["posicio"] = funcions.assignar_lectures(estat["sensors"], estat["numeros"], estat["posicio"])
    total_avisos = funcions.fer_ronda(estat["sensors"], estat["entorn"], estat["historial"],
                                      estat["numero_ronda"])
    estat["desat"] = False
    actualitzar_pantalla()
    mostrar_missatge("Ronda " + str(estat["numero_ronda"]) + " feta. Total d'avisos: " + str(total_avisos))


# Obre una finestra nova amb una taula de lectures
def obrir_taula(llista, titol):
    finestra = tkinter.Toplevel(elements["finestra"])
    finestra.title(titol)
    finestra.geometry("930x420")
    finestra.configure(bg=COLOR_FONS)

    text_titol = tkinter.Label(finestra, text=titol + " (" + str(len(llista)) + " lectures)",
                               font=("Arial", 13, "bold"), bg=COLOR_FONS, fg=COLOR_TEXT, anchor="w")
    text_titol.pack(fill="x", padx=15, pady=(12, 6))

    # Colors foscos per a la taula
    estil = ttk.Style()
    estil.theme_use("clam")
    estil.configure("Treeview", background=COLOR_TARGETA, fieldbackground=COLOR_TARGETA,
                    foreground=COLOR_TEXT, rowheight=24, borderwidth=0)
    estil.configure("Treeview.Heading", background=COLOR_BOTO, foreground=COLOR_TEXT,
                    font=("Arial", 10, "bold"), relief="flat")

    columnes = ["ronda", "entorn", "sensor", "temperatura", "humitat", "bateria", "avisos"]
    taula = ttk.Treeview(finestra, columns=columnes, show="headings")
    taula.heading("ronda", text="Ronda")
    taula.heading("entorn", text="Entorn")
    taula.heading("sensor", text="Sensor")
    taula.heading("temperatura", text="Temperatura (°C)")
    taula.heading("humitat", text="Humitat (%)")
    taula.heading("bateria", text="Bateria (%)")
    taula.heading("avisos", text="Avisos")
    taula.column("ronda", width=60, anchor="center")
    taula.column("entorn", width=130, anchor="center")
    taula.column("sensor", width=60, anchor="center")
    taula.column("temperatura", width=140, anchor="center")
    taula.column("humitat", width=100, anchor="center")
    taula.column("bateria", width=90, anchor="center")
    taula.column("avisos", width=300)
    taula.tag_configure("avis", foreground=COLOR_AVIS)
    taula.pack(fill="both", expand=True, padx=15, pady=(0, 15))

    for entrada in llista:
        avisos = " | ".join(entrada["avisos"])
        if avisos == "":
            avisos = "Cap"
            etiqueta = ""
        else:
            etiqueta = "avis"
        valors = [entrada["ronda"], entrada["entorn"], entrada["sensor"], entrada["temperatura"],
                  entrada["humitat"], entrada["bateria"], avisos]
        taula.insert("", "end", values=valors, tags=[etiqueta])

    # Baixa fins a les lectures més noves
    taula.yview_moveto(1)


# Opció 2: tot l'historial
def veure_historial():
    if estat["historial"] == []:
        mostrar_missatge("L'historial és buit.")
    else:
        obrir_taula(estat["historial"], "Historial")


# Opció 3: només les lectures amb avisos (funció 21)
def veure_avisos():
    amb_avisos = funcions.filtrar_amb_avisos(estat["historial"])
    if amb_avisos == []:
        mostrar_missatge("No hi ha cap lectura amb avisos.")
    else:
        obrir_taula(amb_avisos, "Lectures amb avisos")


# Opció 4: estadístiques (funció 22) en una finestra a part
def veure_estadistiques():
    estadistiques = funcions.calcular_estadistiques(estat["historial"])
    if estadistiques == {}:
        mostrar_missatge("Encara no hi ha lectures per fer estadístiques.")
        return

    finestra = tkinter.Toplevel(elements["finestra"])
    finestra.title("Estadístiques")
    finestra.configure(bg=COLOR_FONS, padx=20, pady=16)

    titol = tkinter.Label(finestra, text="Estadístiques de " + str(len(estat["historial"]))
                          + " lectures (tots els entorns)",
                          font=("Arial", 13, "bold"), bg=COLOR_FONS, fg=COLOR_TEXT)
    titol.grid(row=0, column=0, columnspan=3, sticky="w", pady=(0, 10))

    # Cada magnitud ocupa dues files: el nom i, a sota, tres caixes
    magnituds = [
        ["Temperatura", "temperatura", "°C"],
        ["Humitat", "humitat", "%"],
    ]
    valors = [
        ["Mitjana", "_mitjana"],
        ["Màxima", "_maxima"],
        ["Mínima", "_minima"],
    ]
    fila = 1
    for magnitud in magnituds:
        nom = tkinter.Label(finestra, text=magnitud[0], font=("Arial", 11, "bold"),
                            bg=COLOR_FONS, fg=COLOR_SUAU)
        nom.grid(row=fila, column=0, columnspan=3, sticky="w", pady=(6, 2))
        columna = 0
        for valor in valors:
            numero = estadistiques[magnitud[1] + valor[1]]
            caixa = tkinter.Label(finestra, text=valor[0] + "\n" + str(numero) + " " + magnitud[2],
                                  font=("Arial", 14, "bold"), bg=COLOR_TARGETA, fg=COLOR_TEXT,
                                  width=10, pady=8)
            caixa.grid(row=fila + 1, column=columna, padx=4)
            columna = columna + 1
        fila = fila + 2


# Opció 5: desar (funció 18). Retorna False només si no s'ha pogut desar
def desar():
    if estat["historial"] == []:
        mostrar_missatge("No hi ha cap ronda per desar.")
    elif estat["desat"] == True:
        mostrar_missatge("No hi ha canvis per desar.")
    elif funcions.guardar_historial(estat["historial"], funcions.FITXER_HISTORIAL):
        estat["desat"] = True
        mostrar_missatge("S'han desat " + str(len(estat["historial"])) + " lectures a "
                         + funcions.FITXER_HISTORIAL)
    else:
        messagebox.showerror("Desar", "No s'ha pogut escriure " + funcions.FITXER_HISTORIAL
                             + ". Les rondes noves encara no estan desades.")
        return False
    return True


# Opció 6: sortir. Si hi ha rondes sense desar, ho pregunta (com la funció 24)
def sortir():
    if estat["desat"] == False:
        resposta = messagebox.askyesnocancel("Sortir", "Tens rondes sense desar. Vols desar-les abans de sortir?")
        if resposta == None:
            return
        if resposta == True:
            # Si no s'ha pogut desar, no es tanca per no perdre les rondes
            if desar() == False:
                return
    elements["finestra"].destroy()


def main():
    # Treballa a la carpeta del programa, per trobar sempre els mateixos fitxers
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    finestra = tkinter.Tk()
    finestra.title("SmartIoT")
    finestra.geometry("1000x680")
    finestra.minsize(1000, 600)
    finestra.configure(bg=COLOR_FONS)
    elements["finestra"] = finestra
    crear_pantalla_entorn()
    finestra.mainloop()


main()
