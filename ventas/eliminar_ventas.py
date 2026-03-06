def eliminar_venta(ventas, id_venta):
    for v in ventas:
        if v['idVenta'] == id_venta:
            ventas.remove(v)
            print("Venta eliminada")
            return
    print("Venta no encontrada")

def eliminar_venta_menu(ventas):
    id_venta = int(input("ID venta a eliminar: "))
    eliminar_venta(ventas, id_venta)