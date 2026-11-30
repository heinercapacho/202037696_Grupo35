
def main():
    print("-----------------------------------")
    print("SISTEMA DE AUTOMATIZACION INDUSTRIAL")
    print("-----------------------------------")
    print("1. Control de autoclave")
    print("2. Consulta de registros BME680")
    print("3. Salir")

    opcion = input("Seleccione una opcion: ").strip()

    if opcion == "1":
        print("Modulo de control de autoclave")
    elif opcion == "2":
        print("Modulo de consulta BME680")
    elif opcion == "3":
        print("Sistema finalizado")
    else:
        print("Opcion no valida")


if __name__ == "__main__":
    main()  