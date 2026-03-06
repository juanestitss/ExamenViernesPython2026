def menu_principal(ventas):
    """
    Menú principal para gestionar ventas después del login.
    Opciones: agregar, mostrar, ordenar, buscar, eliminar, salir.
    """
    from ventas.crear_ventas import agregar_venta
    from ventas.mostrar_ventas import mostrar_ventas
    from ventas.ordenar_ventas import ordenar_ventas
    from ventas.buscar_ventas import buscar_venta_menu
    from ventas.eliminar_ventas import eliminar_venta_menu
    while True:
        print("\n--- Menú de Gestión de Ventas ---")
        print("1. Agregar venta")
        print("2. Mostrar ventas")
        print("3. Ordenar ventas por valor")
        print("4. Buscar venta por ID")
        print("5. Eliminar venta")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            agregar_venta(ventas)
        elif opcion == "2":
            mostrar_ventas(ventas)
        elif opcion == "3":
            ordenar_ventas(ventas)
            mostrar_ventas(ventas)
        elif opcion == "4":
            buscar_venta_menu(ventas)
        elif opcion == "5":
            eliminar_venta_menu(ventas)
        elif opcion == "6":
            break
        else:
            print("Opción inválida. Intente de nuevo.")