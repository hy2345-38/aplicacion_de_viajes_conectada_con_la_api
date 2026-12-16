"""Interfaz de usuario para las operaciones sobre users."""

from prettytable import PrettyTable, HRuleStyle

from auxiliares.entradas import solicitar_email, solicitar_id, solicitar_texto
from negocio.negocio_users import (
    get_users, get_user_by_id, post_user, update_user, delete_user
)


def _fila(item):
    """Convierte un user en una fila, incluyendo sus objetos anidados."""
    direccion = item.get('address', {})
    empresa = item.get('company', {})
    geo = direccion.get('geo', {})
    texto_direccion = (
        f"{direccion.get('street', '')}, {direccion.get('suite', '')}, "
        f"{direccion.get('city', '')} {direccion.get('zipcode', '')} "
        f"({geo.get('lat', '')}, {geo.get('lng', '')})"
    )
    texto_empresa = (
        f"{empresa.get('name', '')} - {empresa.get('catchPhrase', '')} "
        f"({empresa.get('bs', '')})"
    )
    return [item.get('id'), item.get('name'), item.get('username'),
            item.get('email'), texto_direccion, item.get('phone'),
            item.get('website'), texto_empresa]


def _mostrar(items):
    """Muestra una lista de users en una tabla."""
    tabla = PrettyTable(hrules=HRuleStyle.ALL)
    tabla.field_names = ['Id', 'Nombre', 'Usuario', 'Email', 'Direccion', 'Telefono', 'Sitio web', 'Empresa']
    tabla.max_width = 30
    for item in items:
        tabla.add_row(_fila(item))
    print(tabla)


def _pedir_id():
    return solicitar_id('Ingrese ID del user', 10)


def _pedir_datos():
    """Solicita los campos de un user, incluyendo address y company."""
    return {
        'name': solicitar_texto('Nombre'),
        'username': solicitar_texto('Nombre de usuario'),
        'email': solicitar_email('Email'),
        'address': {
            'street': solicitar_texto('Calle'),
            'suite': solicitar_texto('Departamento u oficina'),
            'city': solicitar_texto('Ciudad'),
            'zipcode': solicitar_texto('Codigo postal'),
            'geo': {
                'lat': solicitar_texto('Latitud'),
                'lng': solicitar_texto('Longitud'),
            },
        },
        'phone': solicitar_texto('Telefono'),
        'website': solicitar_texto('Sitio web'),
        'company': {
            'name': solicitar_texto('Nombre de la empresa'),
            'catchPhrase': solicitar_texto('Eslogan de la empresa'),
            'bs': solicitar_texto('Rubro de la empresa'),
        },
    }


def obtener_users():
    items = get_users()
    if items:
        _mostrar(items)
    elif items is not None:
        print('La API no devolvio registros.')


def obtener_user_por_id():
    item = get_user_by_id(_pedir_id())
    if item:
        _mostrar([item])


def crear_user():
    post_user(_pedir_datos())


def actualizar_user():
    user_id = _pedir_id()
    update_user(user_id, _pedir_datos())


def eliminar_user():
    delete_user(_pedir_id())
