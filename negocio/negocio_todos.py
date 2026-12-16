"""Operaciones de negocio para el recurso todos."""

from auxiliares.urls import todos_url
from negocio.comun import solicitar, leer_json


def get_todos():
    """GET: devuelve todos los todos."""
    return leer_json(solicitar('GET', todos_url))


def get_todo_by_id(todo_id):
    """GET: devuelve un todo segun su ID."""
    return leer_json(solicitar('GET', f'{todos_url}/{todo_id}'))


def post_todo(datos):
    """POST: crea un todo."""
    respuesta = solicitar('POST', todos_url, datos)
    if respuesta is not None:
        print(f'Creado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def update_todo(todo_id, datos):
    """PUT: actualiza un todo."""
    respuesta = solicitar('PUT', f'{todos_url}/{todo_id}', datos)
    if respuesta is not None:
        print(f'Actualizado con exito (codigo {respuesta.status_code}):')
        print(leer_json(respuesta))


def delete_todo(todo_id):
    """DELETE: elimina un todo."""
    respuesta = solicitar('DELETE', f'{todos_url}/{todo_id}')
    if respuesta is not None:
        print(f'Todo {todo_id} eliminado con exito (codigo {respuesta.status_code}).')
