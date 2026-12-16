"""Operaciones de negocio para el recurso users."""

from auxiliares.urls import users_url
from negocio.comun import solicitar, leer_json


def get_users():
    """GET: devuelve todos los users."""
    return leer_json(solicitar('GET', users_url))


def get_user_by_id(user_id):
    """GET: devuelve un user segun su ID."""
    return leer_json(solicitar('GET', f'{users_url}/{user_id}'))


def post_user(datos):
    """POST: crea un user."""
    respuesta = solicitar('POST', users_url, datos)
    if respuesta is not None:
        print(f'Creado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def update_user(user_id, datos):
    """PUT: actualiza un user."""
    respuesta = solicitar('PUT', f'{users_url}/{user_id}', datos)
    if respuesta is not None:
        print(f'Actualizado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def delete_user(user_id):
    """DELETE: elimina un user."""
    respuesta = solicitar('DELETE', f'{users_url}/{user_id}')
    if respuesta is not None:
        print(f'User {user_id} eliminado con exito (codigo {respuesta.status_code}).')
