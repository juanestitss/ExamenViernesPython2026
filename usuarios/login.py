from .registro import usuarios

def iniciar_sesion():
    """
    Permite iniciar sesión con correo y contraseña.
    Limita a 4 intentos; si falla, bloquea temporalmente.
    Retorna True si exitoso, False si no.
    """
    intentos = 4
    while intentos > 0:
        correo = input("Correo: ")
        password = input("Contraseña: ")
        for u in usuarios:
            if u['correo'] == correo and u['password'] == password:
                print("Login exitoso")
                return True
        intentos -= 1
        print(f"Credenciales incorrectas. Intentos restantes: {intentos}")
    print("Cuenta bloqueada temporalmente")
    return False