print("Bienvenido al Sistema de Gestión de Inventario")

equipos = [
    {"tipo": "Laptop", "marca": "Dell", "modelo": "Latitude", "serie": "DSX123", "ubicacion": "Sistemas"},
    {"tipo": "Servidor", "marca": "HP", "modelo": "ProLiant", "serie": "HPSV98", "ubicacion": "Data Center"},
    {"tipo": "Laptop", "marca": "Apple", "modelo": "MacBook", "serie": "APL777", "ubicacion": "Diseño"}
    ]

def agregar_equipo():
    print("\n--- Agregar equipo ---")
 
    equipo = {
        "tipo": input("Tipo de equipo: "),
        "marca": input("Marca: "),
        "modelo": input("Modelo: "),
        "serie": input("Número de serie: "),
        "ubicacion": input("Ubicación: ")
    }
 
    equipos.append(equipo)
    print("Equipo agregado correctamente.")

def buscar_equipo():
    print("\n--- Buscar equipo ---")
    criterio = input("Ingrese el criterio de búsqueda:\n1. Marca\n2. Tipo\n3. Ubicación\n> ")

    encontrado = False

    if criterio == "1":
        valor = input("Ingrese la marca a buscar: ")
        for equipo in equipos:
            if equipo["marca"].lower() == valor.lower():
                print(f"Equipo encontrado: {equipo}")
                encontrado = True

    elif criterio == "2":
        valor = input("Ingrese el tipo a buscar: ")
        for equipo in equipos:
            if equipo["tipo"].lower() == valor.lower():
                print(f"Equipo encontrado: {equipo}")
                encontrado = True

    elif criterio == "3":
        valor = input("Ingrese la ubicación a buscar: ")
        for equipo in equipos:
            if equipo["ubicacion"].lower() == valor.lower():
                print(f"Equipo encontrado: {equipo}")
                encontrado = True

    else:
        print("Opción inválida.")
        return

    if not encontrado:
        print("No se encontraron equipos.")

def ver_estadisticas():
    print("\n--- Estadísticas del inventario ---")

    por_tipo = {}
    por_ubicacion = {}

    for equipo in equipos:
        tipo = equipo["tipo"]
        ubicacion = equipo["ubicacion"]

        por_tipo[tipo] = por_tipo.get(tipo, 0) + 1
        por_ubicacion[ubicacion] = por_ubicacion.get(ubicacion, 0) + 1

    print("Total de equipos:", len(equipos))

    print("\nCantidad por tipo:")
    for tipo, cantidad in por_tipo.items():
        print(tipo, ":", cantidad)

    print("\nCantidad por ubicación:")
    for ubicacion, cantidad in por_ubicacion.items():
        print(ubicacion, ":", cantidad)

def generar_informe():
    print("\n--- Informe del inventario ---")

    for equipo in equipos:
        print("Tipo:", equipo["tipo"])
        print("Marca:", equipo["marca"])
        print("Modelo:", equipo["modelo"])
        print("Serie:", equipo["serie"])
        print("Ubicación:", equipo["ubicacion"])
        print("----------------------")
        
def menu():
    while True:
        print("\n--- SISTEMA DE INVENTARIO ---")
        print("1. Agregar equipo")
        print("2. Buscar equipo")
        print("3. Ver estadísticas")
        print("4. Generar informe")
        print("5. Salir")

        seleccion = input("Seleccione una opción: ")

        if seleccion == "1":
            agregar_equipo()

        elif seleccion == "2":
            buscar_equipo()

        elif seleccion == "3":
            ver_estadisticas()

        elif seleccion == "4":
            generar_informe()

        elif seleccion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida. Intente nuevamente.")

menu()

'''-Team3-
# Betzabeth Araya
# Manuel Alfaro
# Juan Paipilla
# Dilan Sánchez
# Camilo Mesa
'''