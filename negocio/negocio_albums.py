"""Operaciones de negocio para el recurso albums."""

from auxiliares.urls import albums_url
from negocio.comun import solicitar, leer_json


def get_albums():
    """GET: devuelve todos los albums."""
    return leer_json(solicitar('GET', albums_url))


def get_album_by_id(album_id):
    """GET: devuelve un album segun su ID."""
    return leer_json(solicitar('GET', f'{albums_url}/{album_id}'))


def post_album(datos):
    """POST: crea un album."""
    respuesta = solicitar('POST', albums_url, datos)
    if respuesta is not None:
        print(f'Creado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def update_album(album_id, datos):
    """PUT: actualiza un album."""
    respuesta = solicitar('PUT', f'{albums_url}/{album_id}', datos)
    if respuesta is not None:
        print(f'Actualizado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def delete_album(album_id):
    """DELETE: elimina un album."""
    respuesta = solicitar('DELETE', f'{albums_url}/{album_id}')
    if respuesta is not None:
        print(f'Album {album_id} eliminado con exito (codigo {respuesta.status_code}).')
