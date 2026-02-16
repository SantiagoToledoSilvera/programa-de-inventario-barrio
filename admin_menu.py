# Trabajo de inventario y prestamos de el barrio.
from gestion_datos_her import guardar_info, cargar_info, cargar_prestamo, guardar_prestamos, guardar_user  
from gestion_herramientas import agregar_herramienta, mostrar_herramienta, act_info, quitar_herramienta, buscar_nombre, administrar_prestamos

def corr_datos(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error. Ingresaste un valor escrito en lugar de un valor númerico. Intenta nuevamente.")

def menu_admin(datos_usuario, usuario):
    info = cargar_info()
    soli_prestamo = cargar_prestamo()

    while True:
        print("""
              
\n            Menu de administrador
_________Prestamo de herramientas barrio___________
|1. Agregar herramienta al inventario.           |
|2. Mostrar estado de las herramientas.          |
|3. Buscar herramienta por el nombre.            |
|4. Actualizar estado de la herramienta.         |
|5. Eliminar herramienta de el sistema.          |
|6. Administrar las solicitudes de prestamo      |
|7. Guardar y salir.                             |
|________________________________________________|
""")

        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            id_item = input("\nIngresa el ID de la herramienta. ")
            agregar_herramienta(info, id_item)
            guardar_info(info)
        elif opcion == "2":
            mostrar_herramienta(info)
        elif opcion == "3":
            busqueda_nom = input("Ingrese el nombre de la herramienta que desea consultar: ")
            buscar_nombre(info, busqueda_nom)
        elif opcion == "4":
            id_item = input("\nIngrese el ID de la herramienta: ")
            nombre = input("\nIngrese el nombre de la herrramienta: ")
            stock = corr_datos("\nIngrese la cantidad de herramientas que se tienen: ")
            categoria = input("\nIngrese la categoria de la herramienta: ")
            estado = input("\nIngrese el estado de la herramienta: ")
            precio = corr_datos("\nIngrese el precio aproximado de la herramienta: ")
            act_info(info, id_item, nombre, stock, categoria, estado, precio)
            guardar_info(info)
        elif opcion == "5":
            id_item = input("\n\n\nIngrese el ID de la herramienta para eliminar de el inventario: ")
            quitar_herramienta(info, id_item)
            guardar_info(info)
        elif opcion == "6":
            administrar_prestamos(info, soli_prestamo, datos_usuario)
            guardar_info(info)
            guardar_prestamos(soli_prestamo)
            guardar_user(datos_usuario)

        elif opcion == "7":
            guardar_info(info)
            print("La información ha sido guardada. Cerrando el programa.")
            break
        else:
            print("Opción inválida. Intente nuevamente")
        input("Presione cualquier tecla para continuar......")

