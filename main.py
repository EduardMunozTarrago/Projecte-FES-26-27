# SmartIoT - monitor de sensors IoT per a oficines i sales de servidors

# Límits de cada entorn: (mínim, màxim)
ENTORNS = {
    "1": {
        "nom": "Oficines",
        "temperatura": (20.0, 26.0),
        "humitat": (30.0, 60.0),
    },
    "2": {
        "nom": "Sala de servidors",
        "temperatura": (18.0, 27.0),
        "humitat": (40.0, 60.0),
    },
}


def mostrar_menu_entorn():
    print()
    print("=== SmartIoT ===")
    print("Tria l'entorn que vols monitoritzar:")
    print("  1. Oficines")
    print("  2. Sala de servidors")


def triar_entorn():
    # Torna a preguntar fins que l'opció sigui vàlida
    mostrar_menu_entorn()
    opcio = input("Opció: ").strip()
    while opcio not in ENTORNS:
        print("Opció no vàlida. Escriu 1 o 2.")
        opcio = input("Opció: ").strip()
    return ENTORNS[opcio]


def mostrar_limits(entorn):
    temp_min, temp_max = entorn["temperatura"]
    hum_min, hum_max = entorn["humitat"]
    print()
    print(f"Entorn seleccionat: {entorn['nom']}")
    print(f"  Temperatura: {temp_min} - {temp_max} °C")
    print(f"  Humitat: {hum_min} - {hum_max} %")


def main():
    entorn = triar_entorn()
    mostrar_limits(entorn)


if __name__ == "__main__":
    main()
