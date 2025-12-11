def agregar_estudiante(lista):
    print("\n--- Agregar Estudiante ---")
    nombre = input("Nombre: ").strip()
    while True:
        edad = input("Edad: ")
        if edad.isdigit():
            edad = int(edad)
            break
        else:
            print("La edad debe ser válida")
    while True:
        try:
            promedio = float(input("Promedio: "))
            break
        except ValueError:
            print("Ingrese un promedio válido")

    estudiante = {
        "nombre": nombre,
        "edad": edad,
        "promedio": promedio
    }

    lista.append(estudiante)
    print("Estudiante agregado\n")

def mostrar_estudiantes(lista):
    print("\n--- Lista de Estudiantes ---")
    if not lista:
        print("No hay estudiantes registrados\n")
        return

    for i, est in enumerate(lista, 1):
        print(f"{i}. {est['nombre']} | Edad: {est['edad']} | Promedio: {est['promedio']}")
    print()

def mejor_promedio(lista):
    print("\n--- Estudiante - mejor promedio ---")
    if not lista:
        print("No hay estudiantes registrados\n")
        return

    mejor = max(lista, key=lambda x: x["promedio"])
    print(f"Nombre: {mejor['nombre']}")
    print(f"Edad: {mejor['edad']}")
    print(f"Promedio: {mejor['promedio']}\n")


def buscar_estudiante(lista):
    print("\n--- Buscar por Nombre ---")
    nombre = input("Ingrese nombre a buscar: ").strip().lower()

    encontrados = [est for est in lista if est["nombre"].lower() == nombre]

    if not encontrados:
        print("No se encontró ningún estudiante con ese nombre\n")
        return

    for est in encontrados:
        print(f"Encontrado : {est['nombre']} | Edad: {est['edad']} | Promedio: {est['promedio']}")
    print()
def eliminar_estudiante(lista):
    print("\n---Eliminar Estudiante---")
    nombre = input("Ingrese nombre a eliminar: ").strip().lower()

    for est in lista:
        if est["nombre"].lower() == nombre:
            lista.remove(est)
            print("🗑 Estudiante eliminado\n")
            return

    print("No se encontró el nombre\n")

estudiantes = []

while True:
    print("===== MENÚ PRINCIPAL =====")
    print("1 --Agregar estudiante")
    print("2 --Mostrar estudiantes")
    print("3 --Estudiante con mejor promedio")
    print("4 --Buscar por nombre")
    print("5 --Eliminar por nombre")
    print("6 --Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_estudiante(estudiantes)
    elif opcion == "2":
        mostrar_estudiantes(estudiantes)
    elif opcion == "3":
        mejor_promedio(estudiantes)
    elif opcion == "4":
        buscar_estudiante(estudiantes)
    elif opcion == "5":
        eliminar_estudiante(estudiantes)
    elif opcion == "6":
        print("Fin del programa")
        break
    else:
        print("Opcion inválida\n")