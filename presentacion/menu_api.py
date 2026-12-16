"""Menus para seleccionar grupos de datos y operaciones de JSONPlaceholder."""

from auxiliares import grupos
from presentacion.presentacion_posts import (
    obtener_posts, obtener_post_por_id, crear_post, actualizar_post, eliminar_post
)
from presentacion.presentacion_comments import (
    obtener_comments, obtener_comment_por_id, crear_comment, actualizar_comment, eliminar_comment
)
from presentacion.presentacion_albums import (
    obtener_albums, obtener_album_por_id, crear_album, actualizar_album, eliminar_album
)
from presentacion.presentacion_photos import (
    obtener_photos, obtener_photo_por_id, crear_photo, actualizar_photo, eliminar_photo
)
from presentacion.presentacion_todos import (
    obtener_todos, obtener_todo_por_id, crear_todo, actualizar_todo, eliminar_todo
)
from presentacion.presentacion_users import (
    obtener_users, obtener_user_por_id, crear_user, actualizar_user, eliminar_user
)

OPERACIONES = ("GET (todos)", "GET por ID", "POST", "PUT", "DELETE")

# Funciones de cada grupo, en el mismo orden que OPERACIONES.
ACCIONES = {
    "posts": (obtener_posts, obtener_post_por_id, crear_post, actualizar_post, eliminar_post),
    "comments": (obtener_comments, obtener_comment_por_id, crear_comment, actualizar_comment, eliminar_comment),
    "albums": (obtener_albums, obtener_album_por_id, crear_album, actualizar_album, eliminar_album),
    "photos": (obtener_photos, obtener_photo_por_id, crear_photo, actualizar_photo, eliminar_photo),
    "todos": (obtener_todos, obtener_todo_por_id, crear_todo, actualizar_todo, eliminar_todo),
    "users": (obtener_users, obtener_user_por_id, crear_user, actualizar_user, eliminar_user),
}


def menu_grupo(grupo):
    """Muestra el submenu CRUD del grupo hasta que se elija volver."""
    while True:
        print(f"\n=== Operaciones de {grupo} ===")
        for numero, nombre in enumerate(OPERACIONES, start=1):
            print(f"{numero}. {nombre}")
        print("6. Volver al menu principal")

        seleccion = input("Seleccione una operacion [1-6]: ").strip()
        if seleccion == "6":
            return
        if seleccion in ("1", "2", "3", "4", "5"):
            ACCIONES[grupo][int(seleccion) - 1]()
        else:
            print("Opcion no valida. Intente nuevamente.")


def menu_principal():
    """Muestra el menu principal hasta que el usuario decida salir."""
    while True:
        print("\n=== Menu principal ===")
        for opcion, grupo in grupos.items():
            print(f"{opcion}. {grupo}")
        print("0. Salir")

        seleccion = input("Seleccione una opcion [0-6]: ").strip()
        if seleccion == "0":
            print("Hasta luego.")
            return
        if seleccion in grupos:
            menu_grupo(grupos[seleccion])
        else:
            print("Opcion no valida. Intente nuevamente.")
