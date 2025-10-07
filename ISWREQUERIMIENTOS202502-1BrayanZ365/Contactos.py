#base de datos 
import csv
import os
import time

ARCHIVO = "contactos.csv"

def cargar_contactos():
    contactos = []
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, newline='', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            contactos = list(reader)
    return contactos


def guardar_contactos(contactos):
    with open(ARCHIVO, 'w', newline='', encoding='utf-8') as f:
        campos = ['nombre' 'telefono' 'correo' 'cargo']
        writer = csv.DictWriter(f, fieldnames=campos)
        writer.writeheader()
        writer.writerows(contactos)


def registrar_contacto(contactos):
    nombre = input("Nombre: ").strip()
    telefono = input("Número de teléfono: ").strip()
    correo = input("Correo electrónico: ").strip().lower()
    cargo = input("Cargo: ").strip()

 
    for c in contactos:
        if c['correo'] == correo:
            print("Error: Ya existe un contacto con ese correo.")
            return

    nuevo = {'nombre': nombre, 'telefono': telefono, 'correo': correo, 'cargo': cargo}
    contactos.append(nuevo)
    guardar_contactos(contactos)
    print(" Contacto registrado exitosamente.")


def buscar_contacto(contactos):
    criterio = input("Buscar por nombre o correo: ").strip().lower()
    resultados = [c for c in contactos if criterio in c['nombre'].lower() or criterio in c['correo'].lower()]

    time.sleep(0.5)  

    if resultados:
        print("\n--- Resultados ---")
        for c in resultados:
            print(f"Nombre: {c['nombre']} | Tel: {c['telefono']} | Correo: {c['correo']} | Cargo: {c['cargo']}")
    else:
        print("No se encontró ningún contacto.")


def listar_contactos(contactos):
    time.sleep(0.5)
    if not contactos:
        print(" No hay contactos registrados.")
    else:
        print("\n--- Lista de Contactos ---")
        for i, c in enumerate(contactos, start=1):
            print(f"{i}. {c['nombre']} | {c['telefono']} | {c['correo']} | {c['cargo']}")


def eliminar_contacto(contactos):
    correo = input("Ingrese el correo del contacto a eliminar: ").strip().lower()
    for c in contactos:
        if c['correo'] == correo:
            contactos.remove(c)
            guardar_contactos(contactos)
            print(" Contacto eliminado correctamente.")
            return
    print("No existe un contacto con ese correo.")



def menu():
    contactos = cargar_contactos()

    while True:
        print("\n CONNECTME")
        print("1. Registrar")
        print("2. Buscar")
        print("3. Listar")
        print("4. Eliminar")
        print("5. Salir")

        opcion = input("Seleccione una opción: ").strip()

        if opcion == '1':
            registrar_contacto(contactos)
        elif opcion == '2':
            buscar_contacto(contactos)
        elif opcion == '3':
            listar_contactos(contactos)
        elif opcion == '4':
            eliminar_contacto(contactos)
        elif opcion == '5':
            print(" Saliendo del sistema...")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu()

