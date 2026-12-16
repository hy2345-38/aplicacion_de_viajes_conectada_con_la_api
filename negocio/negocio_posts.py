"""Operaciones de negocio para el recurso posts de JSONPlaceholder."""

from prettytable import PrettyTable

from auxiliares.urls import posts_url
from negocio.comun import solicitar, leer_json


def get_posts(tabla:PrettyTable):
    """Carga las publicaciones en la tabla recibida y la devuelve."""
    publicaciones = leer_json(solicitar('GET', posts_url))

    if publicaciones:
        tabla.field_names = ['Id','Id Usuario','Titulo','Contenido']
        tabla.max_width = 40
        for post in publicaciones:
            tabla.add_row([post['id'], post['userId'], post['title'], post['body']])

    return tabla


def get_post_by_id(post_id):
    """Obtiene y devuelve una publicacion por su ID."""
    return leer_json(solicitar('GET', f'{posts_url}/{post_id}'))


def post_posts(userId, title, body):
    """Crea una publicacion asociada al usuario indicado."""
    post = {'userId': userId, 'title': title, 'body': body}
    respuesta = solicitar('POST', posts_url, post)
    if respuesta is not None:
        print(f'Publicacion creada con exito: {leer_json(respuesta)}')


def update_post(post_id, user_id, title, body):
    """Actualiza los datos de una publicacion existente."""
    post = {'userId': user_id, 'title': title, 'body': body}
    respuesta = solicitar('PUT', f'{posts_url}/{post_id}', post)
    if respuesta is not None:
        print(f'Publicacion actualizada con exito: {leer_json(respuesta)}')


def delete_post(post_id):
    """Elimina la publicacion indicada por su ID."""
    if solicitar('DELETE', f'{posts_url}/{post_id}') is not None:
        print(f'Publicacion {post_id} eliminada con exito.')
