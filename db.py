import sqlite3
import os

os.makedirs("db", exist_ok=True)
conn = sqlite3.connect("db/pedidos.db")
cursor = conn.cursor()


cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT UNIQUE
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS productos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT UNIQUE,
    precio_unitario NUMERIC
)
""")


cursor.execute("""
CREATE TABLE IF NOT EXISTS pedidos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER,
    producto_id INTEGER,
    cantidad INTEGER,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id),
    FOREIGN KEY (producto_id) REFERENCES productos(id)
)
""")
conn.commit()


def get_or_create_cliente(nombre):
    cursor.execute("SELECT id FROM clientes WHERE nombre=?", (nombre,))
    row = cursor.fetchone()
    if row:
        return row[0]
    cursor.execute("INSERT INTO clientes (nombre) VALUES (?)", (nombre,))
    conn.commit()
    return cursor.lastrowid


def get_or_create_producto(nombre, precio):
    cursor.execute("SELECT id FROM productos WHERE nombre=?", (nombre,))
    row = cursor.fetchone()
    if row:
        return row[0]
    cursor.execute(
        "INSERT INTO productos (nombre, precio_unitario) VALUES (?, ?)",
        (nombre, precio)
    )
    conn.commit()
    return cursor.lastrowid


def order_exists(cliente_id, producto_id):
    cursor.execute(
        "SELECT * FROM pedidos WHERE cliente_id=? AND producto_id=?",
        (cliente_id, producto_id)
    )
    return cursor.fetchone() is not None


def save_order(cliente, producto, cantidad, precio):
    cliente_id = get_or_create_cliente(cliente)
    producto_id = get_or_create_producto(producto, precio)

    if order_exists(cliente_id, producto_id):
        return False

    cursor.execute(
        "INSERT INTO pedidos (cliente_id, producto_id, cantidad) VALUES (?, ?, ?)",
        (cliente_id, producto_id, cantidad)
    )
    conn.commit()
    return True
