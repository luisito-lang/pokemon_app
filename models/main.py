from .conexion import conectar_db


def obtener_registros():
    conexion = conectar_db()
    cursor = conexion.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT id, nombre, tipo, vida, ataque, defensa,
                   rareza, precio, descripcion, imagen, fecha_registro
            FROM tarjetas
            ORDER BY id DESC
        """)

        return cursor.fetchall()

    finally:
        cursor.close()
        conexion.close()


def insertar_tarjeta(valores):
    conexion = conectar_db()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            INSERT INTO tarjetas
            (nombre, tipo, vida, ataque, defensa, rareza,
             precio, descripcion, imagen, fecha_registro)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """, valores)

        nuevo_id = cursor.lastrowid
        conexion.commit()

        return nuevo_id

    except Exception:
        conexion.rollback()
        raise

    finally:
        cursor.close()
        conexion.close()


def actualizar_tarjeta(personaje_id, valores):
    conexion = conectar_db()
    cursor = conexion.cursor()

    try:
        cursor.execute("""
            UPDATE tarjetas
            SET nombre=%s, tipo=%s, vida=%s, ataque=%s,
                defensa=%s, rareza=%s, precio=%s,
                descripcion=%s, imagen=%s, fecha_registro=%s
            WHERE id=%s
        """, valores + (personaje_id,))

        filas = cursor.rowcount
        conexion.commit()

        return filas

    except Exception:
        conexion.rollback()
        raise

    finally:
        cursor.close()
        conexion.close()


def eliminar_tarjeta(personaje_id):
    conexion = conectar_db()
    cursor = conexion.cursor()

    try:
        cursor.execute(
            "DELETE FROM tarjetas WHERE id=%s",
            (personaje_id,)
        )

        filas = cursor.rowcount
        conexion.commit()

        return filas

    except Exception:
        conexion.rollback()
        raise

    finally:
        cursor.close()
        conexion.close()