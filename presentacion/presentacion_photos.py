"""Interfaz de usuario para las operaciones sobre photos."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.entradas import solicitar_id, solicitar_texto
from negocio.negocio_photos import (
    get_photos, get_photo_by_id, post_photo, update_photo, delete_photo
)


def _fila(item):
    """Convierte un photo en una fila de la tabla."""
    return [item.get('id'), item.get('albumId'), item.get('title'), item.get('url'), item.get('thumbnailUrl')]


def _mostrar(items):
    """Muestra una lista de photos en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Album', 'Titulo', 'URL', 'URL miniatura']
    tabla.max_width = 30
    for item in items:
        tabla.add_row(_fila(item))
    print(tabla)


def _pedir_id():
    return solicitar_id('Ingrese ID del photo', 5000)


def _pedir_datos():
    """Solicita los campos de un photo."""
    return {
        'albumId': solicitar_id('Id Album', 100),
        'title': solicitar_texto('Titulo'),
        'url': solicitar_texto('URL'),
        'thumbnailUrl': solicitar_texto('URL miniatura'),
    }


def obtener_photos():
    items = get_photos()
    if items:
        _mostrar(items)
    elif items is not None:
        print('La API no devolvio registros.')


def obtener_photo_por_id():
    item = get_photo_by_id(_pedir_id())
    if item:
        _mostrar([item])


def crear_photo():
    post_photo(_pedir_datos())


def actualizar_photo():
    photo_id = _pedir_id()
    update_photo(photo_id, _pedir_datos())


def eliminar_photo():
    delete_photo(_pedir_id())
