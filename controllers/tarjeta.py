from datetime import datetime, time
from decimal import Decimal, InvalidOperation
from urllib.parse import urlparse

from models.main import (
    obtener_registros as modelo_obtener_registros,
    insertar_tarjeta,
    actualizar_tarjeta as modelo_actualizar_tarjeta,
    eliminar_tarjeta as modelo_eliminar_tarjeta
)

TIPOS = ("Guerrero", "Mago", "Defensor", "Arquero", "Otro")

RAREZAS = (
    "Común",
    "Poco común",
    "Rara",
    "Épica",
    "Legendaria",
    "Mítica"
)


class ErrorValidacion(ValueError):
    pass


def validar_datos(datos):

    nombre = datos["nombre"].strip()
    tipo = datos["tipo"].strip()
    rareza = datos["rareza"].strip()
    descripcion = datos["descripcion"].strip()
    imagen = datos["imagen"].strip()
    fecha_texto = datos["fecha_registro"].strip()

    if not nombre:
        raise ErrorValidacion("Escribe el nombre del personaje.")

    if len(nombre) > 100:
        raise ErrorValidacion("El nombre no puede superar los 100 caracteres.")

    if tipo not in TIPOS:
        raise ErrorValidacion("Selecciona un tipo válido.")

    if rareza not in RAREZAS:
        raise ErrorValidacion("Selecciona una rareza válida.")

    if len(descripcion) > 500:
        raise ErrorValidacion("La descripción no puede superar los 500 caracteres.")

    if len(imagen) > 500:
        raise ErrorValidacion("La URL no puede superar los 500 caracteres.")

    if imagen:
        parsed = urlparse(imagen)

        if parsed.scheme not in ("http", "https") or not parsed.netloc:
            raise ErrorValidacion("La imagen debe tener una URL válida.")

    numeros = {}

    for campo in ("vida", "ataque", "defensa"):
        try:
            numero = int(datos[campo].strip())
        except (ValueError, AttributeError):
            raise ErrorValidacion(f"El campo {campo} debe ser un número entero.")

        if numero < 0:
            raise ErrorValidacion(f"El campo {campo} no puede ser negativo.")

        numeros[campo] = numero

    try:
        precio = Decimal(datos["precio"].strip()).quantize(
            Decimal("0.01")
        )
    except (InvalidOperation, AttributeError):
        raise ErrorValidacion("Escribe un precio válido.")

    if not precio.is_finite() or precio < 0 or precio > Decimal("99999999.99"):
        raise ErrorValidacion("El precio no es válido.")

    try:
        fecha = datetime.strptime(
            fecha_texto, "%Y-%m-%d"
        ).date()

    except ValueError:
        raise ErrorValidacion("Utiliza el formato AAAA-MM-DD.")

    fecha_mysql = datetime.combine(fecha, time.min)

    return (
        nombre,
        tipo,
        numeros["vida"],
        numeros["ataque"],
        numeros["defensa"],
        rareza,
        precio,
        descripcion or None,
        imagen or None,
        fecha_mysql
    )


def obtener_registros():
    return modelo_obtener_registros()


def registrar_tarjeta(valores):
    return insertar_tarjeta(valores)


def actualizar_tarjeta(personaje_id, valores):
    return modelo_actualizar_tarjeta(personaje_id, valores)


def eliminar_tarjeta(personaje_id):
    return modelo_eliminar_tarjeta(personaje_id)