
# MAPEO DE REGISTROS DEL SENSOR BME680

mapa_bme680 = {
    "0x60": {
        "nombre": "Configuracion_Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "nombre": "Control_Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "nombre": "Datos_Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}


def buscar_registro(consulta):
    """Busca un registro por direccion o nombre."""
    consulta = consulta.strip().lower()

    registro = mapa_bme680.get(consulta)

    if registro is not None:
        return consulta, registro

    for direccion, datos in mapa_bme680.items():
        nombre = datos.get("nombre", "").lower()

        if nombre == consulta:
            return direccion, datos

    return None, None
