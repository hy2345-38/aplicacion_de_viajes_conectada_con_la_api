"""Funciones compartidas para realizar solicitudes HTTP."""

import requests


def solicitar(metodo, url, datos=None):
    """Envia la solicitud y devuelve la respuesta solo si es 2xx."""
    try:
        respuesta = requests.request(metodo, url, json=datos, timeout=10)
    except requests.RequestException:
        print('No se pudo conectar con la API. Revise su conexion a internet.')
        return None

    if 200 <= respuesta.status_code < 300:
        return respuesta
    print(f'La API respondio con error (codigo {respuesta.status_code}).')
    return None


def leer_json(respuesta):
    """Devuelve los datos de la respuesta, o None si no hay datos validos."""
    if respuesta is None:
        return None
    try:
        return respuesta.json()
    except ValueError:
        print('La API devolvio una respuesta no valida.')
        return None
