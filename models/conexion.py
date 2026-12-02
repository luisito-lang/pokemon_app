import mysql.connector

DB_CONFIG = {
    "host": "127.0.0.1",
    "port": 3306,
    "user": "root",
    "password": "",
    "database": "pokemon_db",
    "charset": "utf8mb4"
}
def mysql_disponible():
    try:
        import mysql.connector
        return True
    except ImportError:
        return False

def conectar_db():
    try:
        conexion = mysql.connector.connect(**DB_CONFIG)
        return conexion

    except mysql.connector.Error as error:
        raise Exception(f"Error de conexión: {error}")