"""Interfaz de usuario para las operaciones sobre albums."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.entradas import solicitar_id, solicitar_texto
from negocio.negocio_albums import (
    get_albums, get_album_by_id, post_album, update_album, delete_album
)


def _fila(item):
    """Convierte un album en una fila de la tabla."""
    return [item.get('id'), item.get('userId'), item.get('title')]


def _mostrar(items):
    """Muestra una lista de albums en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Titulo']
    tabla.max_width = 30
    for item in items:
        tabla.add_row(_fila(item))
    print(tabla)


def _pedir_id():
    return solicitar_id('Ingrese ID del album', 100)


def _pedir_datos():
    """Solicita los campos de un album."""
    return {
        'userId': solicitar_id('Id Usuario', 10),
        'title': solicitar_texto('Titulo'),
    }


def obtener_albums():
    items = get_albums()
    if items:
        _mostrar(items)
    elif items is not None:
        print('La API no devolvio registros.')


def obtener_album_por_id():
    item = get_album_by_id(_pedir_id())
    if item:
        _mostrar([item])


def crear_album():
    post_album(_pedir_datos())


def actualizar_album():
    album_id = _pedir_id()
    update_album(album_id, _pedir_datos())


def eliminar_album():
    delete_album(_pedir_id())
