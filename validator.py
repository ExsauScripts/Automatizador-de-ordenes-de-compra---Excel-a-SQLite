def validar_pedido(fila):
    """
    Recibe una fila del DataFrame (Series de Pandas) y aplica reglas de negocio.
    Retorna: (bool, str) -> (Es valido, Motivo/Error)
    """
    errores = []

    # Validar Cliente (que no esté vacio)
    cliente = str(fila.get('cliente', '')).strip()
    if not cliente or cliente.lower() == 'nan':
        errores.append("Nombre de cliente ausente")

    # Validar Cantidad (debe ser mayor a 0)
    try:
        cantidad = float(fila['cantidad'])
        if cantidad <= 0:
            errores.append(f"Cantidad invalida ({cantidad})")
    except (ValueError, TypeError):
        errores.append("Formato de cantidad no numerico")

    # Validar Precio (debe ser positivo)
    try:
        precio = float(fila['precio'])
        if precio <= 0:
            errores.append(f"Precio invalido ({precio})")
    except (ValueError, TypeError):
        errores.append("Formato de precio no numerico")

    # Validar Producto
    producto = str(fila.get('producto', '')).strip()
    if not producto or producto.lower() == 'nan':
        errores.append("Producto no especificado")

    # Resultado de la validacion
    if errores:
        return False, "; ".join(errores)

    return True, "Validacion exitosa"
