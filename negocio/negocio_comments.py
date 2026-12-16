"""Operaciones de negocio para el recurso comments."""

from auxiliares.urls import comments_url
from negocio.comun import solicitar, leer_json


def get_comments():
    """GET: devuelve todos los comments."""
    return leer_json(solicitar('GET', comments_url))


def get_comment_by_id(comment_id):
    """GET: devuelve un comment segun su ID."""
    return leer_json(solicitar('GET', f'{comments_url}/{comment_id}'))


def post_comment(datos):
    """POST: crea un comment."""
    respuesta = solicitar('POST', comments_url, datos)
    if respuesta is not None:
        print(f'Creado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def update_comment(comment_id, datos):
    """PUT: actualiza un comment."""
    respuesta = solicitar('PUT', f'{comments_url}/{comment_id}', datos)
    if respuesta is not None:
        print(f'Actualizado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def delete_comment(comment_id):
    """DELETE: elimina un comment."""
    respuesta = solicitar('DELETE', f'{comments_url}/{comment_id}')
    if respuesta is not None:
        print(f'Comment {comment_id} eliminado con exito (codigo {respuesta.status_code}).')
