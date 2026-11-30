
# SCRIPT DE CONSULTA SEGURA - BME680

# IMPORTAR DICCIONARIO DEL MODULO
from mapa_bme680 import mapa_bme680

# LIMITE DE INTENTOS
MAX_INTENTOS = 3

print("")
print("SISTEMA DE CONSULTA DE REGISTROS BME680")
print("Registros disponibles: 0x60, 0x61, 0x62")

for intento in range(1, MAX_INTENTOS + 1):

    consulta = input(
        f"\nIntento {intento}/{MAX_INTENTOS} "
        "- Ingrese direccion o nombre: "
    ).strip()

    # CONSULTA SEGURA POR DIRECCION HEXADECIMAL
    registro = mapa_bme680.get(consulta.lower())

    # SI NO EXISTE LA DIRECCION, BUSCA POR NOMBRE
    if registro is None:
        for direccion, datos in mapa_bme680.items():
            if datos.get("nombre", "").lower() == consulta.lower():
                registro = datos
                consulta = direccion
                break

    # MUESTRA DEL RESULTADO
    if registro is not None:
        print("\nCONSULTA EXITOSA")
        print("")
        print(f"Direccion: {consulta}")
        print(f"Registro: {registro.get('nombre')}")
        print(f"Estado: {registro.get('status')}")
        print(f"Calibracion: {registro.get('calib_val')}")
        print(f"Limite operativo: {registro.get('limit')}")
        break

    else:
        print("")
        print("ERROR: Registro no encontrado. Intente nuevamente.")

else:
    print("\nLimite de consultas alcanzado.")
    print("Programa finalizado de forma segura.")

print("\nFin del programa.")
