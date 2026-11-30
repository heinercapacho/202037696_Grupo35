
# CONTROL DEL AUTOCLAVE - TAREA 2

# INICIALIZACION DE VARIABLES
sistema_activo = True
temperatura = 110

# LIMITE DE CICLOS
CICLOS = 4
ciclo = 0

# BUCLE PRINCIPAL
while sistema_activo and ciclo < CICLOS:

    # SIMULACION DE FALLA: SUPERACION DE UMBRAL CRITICO
    if ciclo == 3:
        temperatura = 135

    print(f"Ciclo {ciclo:2d} Temperatura actual: {temperatura} °C")

    # EVALUACION Y CONDICIONES
    if temperatura > 130:
        print("ALERTA CRÍTICA: Parada de emergencia")
        print("Umbral crítico, temperatura superior a 130 °C")
        sistema_activo = False

    elif temperatura < 115:
        print("Estado: Calentando autoclave")
        temperatura += 2

    elif 115 <= temperatura <= 121:
        print("Estado: Fase estable de esterilización")
        temperatura += 1

    else:
        print("Estado: Enfriamiento activo")
        temperatura -= 3

    ciclo += 1