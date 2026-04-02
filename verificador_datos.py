import sqlite3

conn = sqlite3.connect("db/pedidos.db")
cursor = conn.cursor()


cursor.execute("""
    SELECT c.nombre, p.nombre, ped.cantidad, p.precio_unitario
    FROM pedidos ped
    INNER JOIN clientes c ON ped.cliente_id = c.id
    INNER JOIN productos p ON ped.producto_id = p.id
""")
print("=== Pedidos ===")
for row in cursor.fetchall():
    print(row)

cursor.execute("""
    SELECT c.nombre, COUNT(ped.id) as total_pedidos
    FROM clientes c
    LEFT JOIN pedidos ped ON c.id = ped.cliente_id
    GROUP BY c.nombre
""")
print("\n=== Pedidos por cliente ===")
for row in cursor.fetchall():
    print(row)
