"""Operaciones de negocio para el recurso photos."""

from auxiliares.urls import photos_url
from negocio.comun import solicitar, leer_json


def get_photos():
    """GET: devuelve todos los photos."""
    return leer_json(solicitar('GET', photos_url))


def get_photo_by_id(photo_id):
    """GET: devuelve un photo segun su ID."""
    return leer_json(solicitar('GET', f'{photos_url}/{photo_id}'))


def post_photo(datos):
    """POST: crea un photo."""
    respuesta = solicitar('POST', photos_url, datos)
    if respuesta is not None:
        print(f'Creado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def update_photo(photo_id, datos):
    """PUT: actualiza un photo."""
    respuesta = solicitar('PUT', f'{photos_url}/{photo_id}', datos)
    if respuesta is not None:
        print(f'Actualizado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def delete_photo(photo_id):
    """DELETE: elimina un photo."""
    respuesta = solicitar('DELETE', f'{photos_url}/{photo_id}')
    if respuesta is not None:
        print(f'Photo {photo_id} eliminado con exito (codigo {respuesta.status_code}).')
