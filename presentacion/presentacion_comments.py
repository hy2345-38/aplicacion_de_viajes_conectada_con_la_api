"""Interfaz de usuario para las operaciones sobre comments."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.entradas import solicitar_email, solicitar_id, solicitar_texto
from negocio.negocio_comments import (
    get_comments, get_comment_by_id, post_comment, update_comment, delete_comment
)


def _fila(item):
    """Convierte un comment en una fila de la tabla."""
    return [item.get('id'), item.get('postId'), item.get('name'), item.get('email'), item.get('body')]


def _mostrar(items):
    """Muestra una lista de comments en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Post', 'Nombre', 'Email', 'Contenido']
    tabla.max_width = 30
    for item in items:
        tabla.add_row(_fila(item))
    print(tabla)


def _pedir_id():
    return solicitar_id('Ingrese ID del comment', 500)


def _pedir_datos():
    """Solicita los campos de un comment."""
    return {
        'postId': solicitar_id('Id Post', 100),
        'name': solicitar_texto('Nombre'),
        'email': solicitar_email('Email'),
        'body': solicitar_texto('Contenido'),
    }


def obtener_comments():
    items = get_comments()
    if items:
        _mostrar(items)
    elif items is not None:
        print('La API no devolvio registros.')


def obtener_comment_por_id():
    item = get_comment_by_id(_pedir_id())
    if item:
        _mostrar([item])


def crear_comment():
    post_comment(_pedir_datos())


def actualizar_comment():
    comment_id = _pedir_id()
    update_comment(comment_id, _pedir_datos())


def eliminar_comment():
    delete_comment(_pedir_id())
