"""Funciones para solicitar y validar datos del usuario."""


def solicitar_id(mensaje, maximo):
    """Solicita un entero entre 1 y el maximo indicado."""
    while True:
        try:
            numero = int(input(f'{mensaje} [1-{maximo}]: '))
        except ValueError:
            print('Ingrese un numero entero valido.')
            continue
        if 1 <= numero <= maximo:
            return numero
        print(f'El numero debe estar entre 1 y {maximo}.')


def solicitar_texto(mensaje):
    """Solicita un texto que no este vacio."""
    while True:
        texto = input(f'{mensaje}: ').strip()
        if texto:
            return texto
        print('Este campo no puede estar vacio.')


def solicitar_email(mensaje):
    """Solicita un correo con un formato basico valido."""
    while True:
        email = solicitar_texto(mensaje)
        usuario, _, dominio = email.partition('@')
        if usuario and '.' in dominio and ' ' not in email:
            return email
        print('Ingrese un correo valido, por ejemplo nombre@correo.com')


def solicitar_booleano(mensaje):
    """Solicita s o n y devuelve True o False."""
    while True:
        valor = input(f'{mensaje} (s/n): ').strip().lower()
        if valor in ('s', 'n'):
            return valor == 's'
        print('Responda con s o n.')
