
# SISTEMA INTEGRADO - TAREA 5

from control_autoclave import ejecutar_autoclave
from consulta_registros import consultar_bme680


def mostrar_menu():
    """Muestra las opciones del sistema integrado."""
    print("\nSISTEMA DE AUTOMATIZACION")
    print("1. Control del autoclave")
    print("2. Consulta de registros BME680")
    print("0. Salir")


def main():
    """Ejecuta el menu principal del sistema."""
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ").strip()

        if opcion == "1":
            ejecutar_autoclave()

        elif opcion == "2":
            consultar_bme680()

        elif opcion == "0":
            print("Sistema finalizado.")
            break

        else:
            print("Opcion no valida. Intente nuevamente.")


if __name__ == "__main__":
    main()
