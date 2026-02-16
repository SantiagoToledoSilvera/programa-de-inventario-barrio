import json
from datetime import datetime
# datos inventario

def cargar_info(nom_inv = "inventario.json"):
    try:
        with open(nom_inv, "r")as invn:
            return json.load(invn)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    
def guardar_info(info, nom_inv = "inventario.json"):
    try:
        with open(nom_inv, "w") as invn:
            json.dump(info, invn)
    except Exception as ex:
        print("Error al guardar el archivo.", ex)

# datos usuarios.

def cargar_user(datos_usuario = "cuentas.json"):
    try:
        with open(datos_usuario, "r")as acc:
            return json.load(acc)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    
def guardar_user(info, datos_usuario = "cuentas.json"):
    try:
        with open(datos_usuario, "w") as acc:
            json.dump(info, acc)
    except Exception as ex:
        print("Error al guardar la información del usuario.", ex)

# datos prestamos

def cargar_prestamo(soli_prestamo = "prestamos.json"):
    try:
        with open(soli_prestamo, "r")as pres:
            return json.load(pres)
    except (FileNotFoundError, json.JSONDecodeError):
        return {}
    
def guardar_prestamos(info, soli_prestamo = "prestamos.json"):
    try:
        with open(soli_prestamo, "w") as acc:
            json.dump(info, acc)
    except Exception as ex:
        print("Error al procesar el prestamo del usuario.", ex)

# Guardado de eventos

def cargar_logs(nombre_archivo = "logs.json"):
    try:
        with open(nombre_archivo, "r") as log:
            return json.load(log)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def guardar_logs(logs, nombre_archivo = "logs.json"):
    try:
        with open(nombre_archivo, "w") as log:
            json.dump(logs, log, indent=4)
    except Exception as ex:
        print("Error al guardar los logs:", ex)

def registrar_evento(usuario, tipo_evento, descripcion):
    logs = cargar_logs()

    evento = {
        "fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "usuario": usuario,
        "tipo": tipo_evento,
        "descripcion": descripcion
    }

    logs.append(evento)
    guardar_logs(logs)