from gestion_datos_her import registrar_evento
#_____________________________________________funciones para menu admin

def agregar_herramienta(info, id_item, stock = None):
    if id_item in info:
        print("La herramienta ingresada ya existe.")
        return
    
    info[id_item] = {} if stock is None else 0
    print("herramienta agregada exitosamente.")

def mostrar_herramienta(info):
    if not info:
        print("No hay ninguna herramienta registrada en el sistema.")
        return
    for id_item, datos in info.items():
        print(f"\n{'_' * 40}\n")
        print(f"ID: {id_item}")
        print(f"\tNombre: {datos.get('nombre', 0)}")
        print(f"\tStock: {datos.get('stock', 0)}")
        print(f"\tCategoría: {datos.get('categoria', 0)}")
        print(f"\tEstado: {datos.get('estado', 0)}")
        print(f"\tPrecio: {datos.get('precio', 0)}")
        print(f"{'_' * 40}\n")

def buscar_nombre(info, busqueda_nom):
    for id_item, datos in info.items():
        if datos.get("nombre", "").lower() == busqueda_nom.lower():
            print(f"\n{'_'*40}")
            print(f"ID: {id_item}")
            print(f"\tNombre: {datos.get('nombre', 0)}")
            print(f"\tStock: {datos.get('stock', 0)}")
            print(f"\tCategoría: {datos.get('categoria', 0)}")
            print(f"\tEstado: {datos.get('estado', 0)}")
            print(f"\tPrecio: {datos.get('precio', 0)}")
            print(f"{'_'*40}\n")
            return
    print("No se encontró la herramienta ingresada.")

def act_info(info, id_item, nombre, stock, categoria, estado, precio):
    if id_item not in info:
        print("La herramienta no existe.")
        return
    info[id_item]["nombre"] = nombre
    info[id_item]["stock"] = stock
    info[id_item]["categoria"] = categoria
    info[id_item]["estado"] = estado
    info[id_item]["precio"] = precio
    print(f"El stock es de {stock} modificado para la herramienta {id_item} - {nombre}, su categoria es {categoria}, el estado actual es {estado} y su precio estimado es de {precio}.")

def quitar_herramienta(info, id_item):
    if id_item not in info:
        print(f"La herramienta con id {id_item} no esta registrada en el inventario.")
        return
    
    del info[id_item]
    print(f"La herramienta con el id {id_item} ha sido eliminada.")

def administrar_prestamos(info, soli_prestamo, datos_usuario):
    if not soli_prestamo:
        print("No hay solicitudes de préstamo pendientes.")
        return

    while True:
        print("\nSolicitudes de préstamo pendientes:")
        pendientes = {k: v for k, v in soli_prestamo.items() if v["estado"] == "pendiente"}

        if not pendientes:
            print("No hay solicitudes pendientes.")
            break

        for pid, solicitud in pendientes.items():
            usuario = solicitud["usuario"]
            id_item = solicitud["id_item"]
            cantidad = solicitud["cantidad"]
            print(f"ID Solicitud: {pid} | Usuario: {usuario} | Herramienta: {id_item} | Cantidad: {cantidad}")

        eleccion = input("\nIngrese el ID de la solicitud a procesar (o 'salir' para volver al menú): ").strip()
        if eleccion.lower() == "salir":
            break

        if eleccion not in pendientes:
            print("ID de solicitud inválido. Intente nuevamente.")
            continue

        solicitud = soli_prestamo[eleccion]
        id_item = solicitud["id_item"]
        cantidad = solicitud["cantidad"]
        usuario = solicitud["usuario"]

        opcion = input("Aprobar (A) / Rechazar (R): ").strip().upper()
        if opcion == "A":
            if info[id_item]["stock"] >= cantidad:
                info[id_item]["stock"] -= cantidad
                solicitud["estado"] = "aprobado"
                print(f"Préstamo aprobado. Stock actualizado: {info[id_item]['stock']} unidades restantes.")
            else:
                print("No hay suficiente stock. No se puede aprobar.")
        elif opcion == "R":
            solicitud["estado"] = "rechazado"
            print("Préstamo rechazado.")
        else:
            print("Opción inválida.")
            continue

        for prest in datos_usuario[usuario]["prestamos_activos"]:
            if prest["id_item"] == id_item and prest["cantidad"] == cantidad and prest["estado"] == "pendiente":
                prest["estado"] = solicitud["estado"]
                break

    print("Todas las solicitudes pendientes han sido procesadas.")



#______________________________________________________________funciones para menu usuario

def solicitar_prestamo(info, soli_prestamo, datos_usuario, usuario):
    id_item = input("Ingrese el ID de la herramienta: ")

    if id_item not in info:
        print("La herramienta no existe.")
        return

    try:
        cantidad = int(input("Cantidad que desea pedir: "))
    except ValueError:
        print("La cantidad ingresada debe ser númerica. Intente nuevamente.")
        return

    if cantidad <= 0:
        print("La cantidad minima para el prestamo debe ser de 1. Intente nuevamente.")
        return
    
    if info[id_item]["stock"] < cantidad:
        print("No hay suficiente stock disponible.")

        registrar_evento(
            usuario,
            "ERROR_PRESTAMO",
            f"Se intentó pedir {cantidad} unidades del item {id_item} pero solo hay {info[id_item]['stock']}")
        return

    solicitud = {
        "usuario": usuario,
        "id_item": id_item,
        "cantidad": cantidad,
        "estado": "pendiente"}

    prestamo_id = str(len(soli_prestamo) + 1)
    soli_prestamo[prestamo_id] = solicitud

    datos_usuario[usuario]["prestamos_activos"].append(solicitud)

    print("Solicitud enviada al administrador para aprovación")

