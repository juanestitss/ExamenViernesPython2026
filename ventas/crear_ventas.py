def agregar_venta(ventas):
    id_venta = max([v['idVenta'] for v in ventas]) + 1 if ventas else 1
    nombre = input("Nombre cliente: ")
    mesa = int(input("Número mesa: "))
    plato = input("Plato principal: ")
    valor = float(input("Valor consumo: "))
    print("Método de pago:")
    print("1. EFECTIVO")
    print("2. TARJETA")
    print("3. TRANSFERENCIA")
    opcion = input("Seleccione (1, 2 o 3): ")
    if opcion == "1":
        pago = "EFECTIVO"
    elif opcion == "2":
        pago = "TARJETA"
    elif opcion == "3":
        pago = "TRANSFERENCIA"
    else:
        pago = input("Método pago (otro): ")
    print("Estado del pedido:")
    print("1. ENTREGADO")
    print("2. PENDIENTE")
    opcion_estado = input("Seleccione (1 o 2): ")
    if opcion_estado == "1":
        estado = "ENTREGADO"
    elif opcion_estado == "2":
        estado = "PENDIENTE"
    else:
        estado = input("Estado pedido (otro): ")
    venta = {
        "idVenta": id_venta,
        "nombreCliente": nombre,
        "numeroMesa": mesa,
        "platoPrincipal": plato,
        "valorConsumo": valor,
        "metodoPago": pago,
        "estadoPedido": estado
    }
    ventas.append(venta)
    print("Venta agregada")
