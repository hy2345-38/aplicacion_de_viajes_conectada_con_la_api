# Proyecto: API JSONPlaceholder

Este proyecto consume [JSONPlaceholder](https://jsonplaceholder.typicode.com), una API publica de prueba. Permite practicar solicitudes HTTP con distintos grupos de datos.

> **Estado del proyecto:** CRUD implementado para posts, comments, albums, photos, todos y users.

---

## Ejecutar la aplicacion

Se requiere Python y las dependencias `requests` y `prettytable`. Si no estan instaladas en el interprete seleccionado, instalar con:

```bash
python -m pip install requests prettytable
```

Iniciar la aplicacion desde la carpeta del proyecto:

```bash
python main.py
```

El menu principal permite seleccionar uno de estos grupos:

1. `posts`
2. `comments`
3. `albums`
4. `photos`
5. `todos`
6. `users`

Cada grupo tiene su submenu con GET, GET por ID, POST, PUT y DELETE. POST, PUT y DELETE son simulados.
