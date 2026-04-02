# Automatizador de Pedidos — Excel a SQLite

Script en Python que automatiza la carga de pedidos desde un archivo Excel a una base de datos SQLite relacional, con validacion de datos, deteccion de duplicados y envio a API externa.

## Tecnologias

- Python (pandas, requests, sqlite3, logging)
- SQL (SQLite con tablas relacionales e INNER/LEFT JOIN)
- API REST (HTTP POST con manejo de errores)

## Estructura

- `main.py` — flujo principal
- `db.py` — conexion y operaciones SQL
- `validator.py` — validacion de reglas de negocio
- `api_client.py` — integracion con API externa
- `logger.py` — sistema de logs

## Como usar

1. Colocar el archivo Excel en `data/pedidos.xlsx`
2. Ejecutar `python src/main.py`
3. Verificar resultados con `python src/verificador_datos.py`
