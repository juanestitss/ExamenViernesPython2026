usuarios = []

def registrar_usuario():
    """
    Registra un nuevo usuario con correo y contraseña.
    Verifica si el correo ya existe antes de registrar.
    """
    correo = input("Correo: ")
    for u in usuarios:
        if u['correo'] == correo:
            print("Usuario ya existe")
            return
    password = input("Contraseña: ")
    usuarios.append({'correo': correo, 'password': password})
    print("Usuario registrado")