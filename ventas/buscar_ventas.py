def buscar_venta(ventas, id_venta):
    for v in ventas:
        if v['idVenta'] == id_venta:
            return v
    return None

def buscar_venta_menu(ventas):
    id_venta = int(input("ID venta a buscar: "))
    venta = buscar_venta(ventas, id_venta)
    if venta:
        print(venta)
    else:
        print("Venta no encontrada")