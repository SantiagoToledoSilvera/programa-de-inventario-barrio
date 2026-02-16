from gestion_datos_her import cargar_info, guardar_info, cargar_prestamo, guardar_prestamos
from gestion_herramientas import mostrar_herramienta, buscar_nombre, solicitar_prestamo

def menu_usuario(datos_usuario, usuario):
    info = cargar_info()
    soli = cargar_prestamo()

    while True:
        print("""
\n               MENU DE USUARIO
_________Prestamo de herramientas barrio__________
|1. Mostrar estado de las herramientas.          |
|2. Buscar herramienta por el nombre.            |
|3. Pedir prestamo.                              |
|4. Guardar y salir.                             |
|________________________________________________|
""")
        

        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            mostrar_herramienta(info)
        elif opcion == "2":
            busqueda_nom = input("Ingrese el nombre de la herramienta que desea consultar: ")
            buscar_nombre(info, busqueda_nom)
        elif opcion == "3":
            solicitar_prestamo(info, soli, datos_usuario, usuario)
        elif opcion == "4":
            guardar_prestamos(soli)
            guardar_info(info)
            print("La información ha sido guardada. Cerrando el programa.")
            break
        else:
            print("Opción inválida. Intente nuevamente")
        input("Presione cualquier tecla para continuar......")




    
