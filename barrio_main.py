# Menu de inicio para el programa
from gestion_datos_her import cargar_user, guardar_user
from user_menu import menu_usuario
from admin_menu import menu_admin
from gestion_datos_her import registrar_evento

def registrar_usuario(datos_usuario):

    username = input("Ingrese su nombre para inicio de sesion: ")

    if username in datos_usuario:
        print("El usuario ya existe.")
        return

    password = input("Ingrese contraseña: ")
    nombre = input("Ingrese su nombre completo: ")
    telefono = input("Teléfono: ")
    direccion = input("Dirección: ")
    tipo_user = input("Tipo de usuario? (residente o administrador): ")

    datos_usuario[username] = {
        "password": password,
        "rol": tipo_user,
        "nombre": nombre,
        "telefono": telefono,
        "direccion": direccion,
        "prestamos_activos": []
    }

    print("Usuario registrado exitosamente.\n")
    return

def iniciar_sesion(datos_usuario):

    username = input("Usuario de inicio de sesion: ")
    password = input("Contraseña: ")

    if username in datos_usuario and datos_usuario[username]["password"] == password:
        print("Inicio de sesión exitoso.")

        if datos_usuario[username]["rol"] == "administrador":
            print("Ingresaste como una cuenta de administrador.\n")
        else:
            print("Ingresaste como una cuenta residente.\n")
        return username
    else:
        print("Credenciales incorrectas.")
        registrar_evento(
            username,
            "LOGIN_FALLIDO",
            "Intento de inicio de sesión incorrecto"
    )
        return


def main_menu():

    datos_usuario = cargar_user() 

    while True:
        print("""Bienvenido al inventario de el barrio. 
        1. Iniciar sesión.
        2. Crear nuevo usuario.
        3. Cerrar el programa.      """)

        seleccion = input("Opcion? " )

        if seleccion == "1":
            usuario = iniciar_sesion(datos_usuario)

            if usuario:
                rol = datos_usuario[usuario]["rol"]
                if rol == "administrador":
                    menu_admin(datos_usuario, usuario)
                else:
                    menu_usuario(datos_usuario, usuario)
        elif seleccion == "2":
            registrar_usuario(datos_usuario)
            guardar_user(datos_usuario)
        elif seleccion == "3":
            print("Cerrando el programa...")
            break
        else:
            print("Opción inválida.")


main_menu()