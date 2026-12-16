"""Interfaz de usuario para las operaciones sobre todos."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.entradas import solicitar_booleano, solicitar_id, solicitar_texto
from negocio.negocio_todos import (
    get_todos, get_todo_by_id, post_todo, update_todo, delete_todo
)


def _fila(item):
    """Convierte un todo en una fila de la tabla."""
    return [item.get('id'), item.get('userId'), item.get('title'), item.get('completed')]


def _mostrar(items):
    """Muestra una lista de todos en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Id Usuario', 'Titulo', 'Completado']
    tabla.max_width = 30
    for item in items:
        tabla.add_row(_fila(item))
    print(tabla)


def _pedir_id():
    return solicitar_id('Ingrese ID del todo', 200)


def _pedir_datos():
    """Solicita los campos de un todo."""
    return {
        'userId': solicitar_id('Id Usuario', 10),
        'title': solicitar_texto('Titulo'),
        'completed': solicitar_booleano('Completado?'),
    }


def obtener_todos():
    items = get_todos()
    if items:
        _mostrar(items)
    elif items is not None:
        print('La API no devolvio registros.')


def obtener_todo_por_id():
    item = get_todo_by_id(_pedir_id())
    if item:
        _mostrar([item])


def crear_todo():
    post_todo(_pedir_datos())


def actualizar_todo():
    todo_id = _pedir_id()
    update_todo(todo_id, _pedir_datos())


def eliminar_todo():
    delete_todo(_pedir_id())
