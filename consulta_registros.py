
# SCRIPT DE CONSULTA SEGURA - BME680

from mapa_bme680 import buscar_registro

MAX_INTENTOS = 3


def consultar_bme680():
    """Permite consultar registros del sensor BME680."""
    print("\nSISTEMA DE CONSULTA DE REGISTROS BME680")
    print("Registros disponibles: 0x60, 0x61, 0x62")

    for intento in range(1, MAX_INTENTOS + 1):
        consulta = input(
            f"\nIntento {intento}/{MAX_INTENTOS} "
            "- Ingrese direccion o nombre: "
        )

        direccion, registro = buscar_registro(consulta)

        if registro is not None:
            print("\nCONSULTA EXITOSA")
            print(f"Direccion: {direccion}")
            print(f"Registro: {registro.get('nombre')}")
            print(f"Estado: {registro.get('status')}")
            print(f"Calibracion: {registro.get('calib_val')}")
            print(f"Limite operativo: {registro.get('limit')}")
            return

        print("\nERROR: Registro no encontrado.")

    print("\nLimite de consultas alcanzado.")
    print("Programa finalizado de forma segura.")
