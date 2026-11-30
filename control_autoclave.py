
# CONTROL DEL AUTOCLAVE - TAREA 2

CICLOS = 4
TEMPERATURA_INICIAL = 110


def ejecutar_autoclave():
    """Simula el control de temperatura del autoclave."""
    sistema_activo = True
    temperatura = TEMPERATURA_INICIAL
    ciclo = 0

    while sistema_activo and ciclo < CICLOS:
        if ciclo == 3:
            temperatura = 135

        print(
            f"Ciclo {ciclo:2d} "
            f"Temperatura actual: {temperatura} °C"
        )

        if temperatura > 130:
            print("ALERTA CRITICA: Parada de emergencia")
            print("Temperatura superior a 130 °C")
            sistema_activo = False

        elif temperatura < 115:
            print("Estado: Calentando autoclave")
            temperatura += 2

        elif 115 <= temperatura <= 121:
            print("Estado: Fase estable de esterilizacion")
            temperatura += 1

        else:
            print("Estado: Enfriamiento activo")
            temperatura -= 3

        ciclo += 1

    print("\nControl del autoclave finalizado.")
