import sqlite3
import os

os.chdir(os.path.dirname(__file__))

conexion = sqlite3.connect("TT-python.db")

cursor = conexion.cusor()

cursor.execute("""CREATE TABLE IF NOT EXISTS productos(id INTEGER PRIMARY KEY AUTOINCREMENT,
               nombre TEXT NOT NULL,
               precio REAL NOT NULL)""")

cursor.execute("""INSERT INTO productos (nombre, precio) VALUES (?,?)""", lapiz)

cursor.execute("""INSERT INTO productos (nombre, precio)
               VALUES ({data1}, {data2})
               """)

conexion.commit()

cursor.execute("SELECT * FROM productos")
productos = cursor.fetchall()



conexion.close()