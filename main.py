import pandas as pd
from validator import validar_pedido
from db import order_exists, save_order
from api_client import send_order
from logger import log_info, log_error

df = pd.read_excel("data/pedidos.xlsx")

df.columns = [col.strip().lower() for col in df.columns]


df = df.rename(columns={
    "clientes": "cliente",
    "precio (individal)": "precio_unitario"
})

print(df.columns)  # debug

for _, row in df.iterrows():
    order = {
        "cliente": row["cliente"],
        "producto": row["producto"],
        "cantidad": row["cantidad"],
        "precio": row["precio_unitario"]
    }

    valid, error = validar_pedido(order)
    if not valid:
        log_error(f"Pedido inválido: {order} - {error}")
        continue

    try:
        send_order(order)
        guardado = save_order(
            order["cliente"], order["producto"],
            order["cantidad"], order["precio"]
        )
        if guardado:
            log_info(f"Pedido procesado: {order}")
        else:
            log_info(f"Pedido duplicado ignorado: {order}")
    except Exception as e:
        log_error(f"Error enviando pedido: {order} - {e}")
