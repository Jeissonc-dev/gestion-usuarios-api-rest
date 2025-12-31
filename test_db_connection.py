import mysql.connector
from mysql.connector import Error

def test_mysql_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            port=3306,
            database="gestion_usuarios_db",
            user="root",
            password="Tu_Contraseña"   
        )

        if connection.is_connected():
            db_info = connection.get_server_info()
            print("Conexión exitosa a MySQL")
            print("Versión del servidor:", db_info)

            cursor = connection.cursor()
            cursor.execute("SELECT DATABASE();")
            record = cursor.fetchone()
            print("Base de datos actual:", record[0])

    except Error as e:
        print("Error al conectar a MySQL:")
        print(e)

    finally:
        if 'connection' in locals() and connection.is_connected():
            cursor.close()
            connection.close()
            print("Conexión cerrada")

if __name__ == "__main__":
    test_mysql_connection()
