def ordenar_ventas(ventas):
    ventas.sort(key=lambda x: x['valorConsumo'])
    print("Ventas ordenadas por valorConsumo")