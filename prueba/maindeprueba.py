import sqlite3
import os


def crear_db(archivo_db):
    conexion = sqlite3.connect(archivo_db)
    conexion.close()

def crear_tabla():
    conexion = sqlite3.connect(archivo_db)
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS {table_nombre} (
                   "id" INTEGER NOT NULL,
                   "nombre" TEXT NOT NULL,
                   "precio" REAL NOT NULL,
                   PRIMARY KEY ({pk} AUTOINCREMENT)
                   );
        """)

def agregar_registro():
    conexion = sqlite3.connect(archivo_db)
    cursor = conexion.cursor()
    cursor.execute(f"INSERT INTO {table_nombre} (nombre,precio) VALUES(?,?),(nombre, precio)")
    conexion.commit()
    conexion.close()
    
def main():
    os.chdir(os.path.dirname(__file__))

    archivo_db = "productos.db"
    table_nombre = "productos"


    crear_db(archivo_db)



    if __name__ == "name"