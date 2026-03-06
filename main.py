from usuarios.registro import registrar_usuario, usuarios
from usuarios.login import iniciar_sesion
from menu.menu_principal import menu_principal
from ventas.datos_ventas import ventas_restaurante

def main():
    """
    Función principal del programa.
    Muestra el menú inicial para registro, login o salida.
    """
    while True:
        print("\n=== Sistema de Gestión de Restaurante ===")
        print("1. Registrar usuario")
        print("2. Iniciar sesión")
        print("3. Salir")
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            registrar_usuario()
        elif opcion == "2":
            if not usuarios:
                print("No hay usuarios registrados. Registre uno primero.")
            elif iniciar_sesion():
                menu_principal(ventas_restaurante)
            else:
                print("Programa finalizado debido a intentos agotados.")
                break
        elif opcion == "3":
            print("el profe juanjo es el mejor")1
            break
        else:
            print("Opción inválida. Intente de nuevo.")

if __name__ == "__main__":
    main()


if __name__ == "__main__":
    main()
