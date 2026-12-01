biblioteca = []
# Blibioteca en la que se almacen los videojuegos


def añadir(datos):
    """Funcion para introducir juegos en la lista"""
    while True:
        titulo = input("Introduce el título: ")
        if titulo:
            break
        else:
            print("Título inválido")
    # Válidacion del título para evitar titulos vacios

    genero = input("Introduce el género: ")
    plataforma = input("Introduce la plataforma: ")
    while True:
        try:
            horas = int(input("Introduce las horas de juego: "))
            if horas >= 0:
                break
            else:
                print("Las horas no pueden ser negativas")
        except ValueError:
            print("Valor de horas no válido, introduce un entero")
    if len(datos) == 0:
        id = 0
    else:
        id = datos[-1]["Id"] + 1
    nuevo_juego = {
        "Id": id,
        "Título": titulo,
        "Género": genero,
        "Plataforma": plataforma,
        "Horas de juego": horas,
    }
    datos.append(nuevo_juego)


def buscar(datos):
    """Funcion para buscar juegos en la lista"""
    # Puede devolver mas de un juego si coincide parte del nombre
    if not datos:
        print("Biblioteca vacía")
        return
    busqueda = input("Introduce el título a encontrar: ")
    encontrado = False
    for juego in datos:
        if busqueda.lower() in juego["Título"].lower():
            print(
                "\nJuego encontrado: "
                + "\nId: "
                + str(juego["Id"])
                + "\nTítulo: "
                + juego["Título"]
                + "\nGénero: "
                + juego["Género"]
                + "\nPlataforma: "
                + juego["Plataforma"]
                + "\nHoras de juego: "
                + str(juego["Horas de juego"])
            )
            encontrado = True
    if not encontrado:
        print("Juego no encontrado")


def modificar(datos):
    """Funcion para modificar datos de juegos en la lista"""
    if not datos:
        print("Biblioteca vacía")
        return
    try:
        juegoCambio = int(input("Introduce el Id del juego que quieras modificar: "))
    except ValueError:
        print("Id no válida")
        return
    encontrado = False
    for juego in datos:
        if juegoCambio == juego["Id"]:
            while True:
                opcion = input("""
                ---Introduce el dato a cambiar---
                1. Título
                2. Género
                3. Plataforma
                4. Horas de juego
                5. Salir
                Elige una opción: """).strip()
                if opcion == "1":
                    juego["Título"] = input("Introduce el nuevo título: ")
                elif opcion == "2":
                    juego["Género"] = input("Introduce el nuevo género: ")
                elif opcion == "3":
                    juego["Plataforma"] = input("Introduce la nueva plataforma: ")
                elif opcion == "4":
                    while True:
                        try:
                            horas = int(input("Introduce las nuevas horas de juego: "))
                            if horas >= 0:
                                juego["Horas de juego"] = horas
                                break
                            else:
                                print("Las horas no pueden ser negativas")
                        except ValueError:
                            print("Valor de horas no válido, introduce un entero")
                elif opcion == "5":
                    print("No más cambios")
                    return
                else:
                    print("Opción no válida")
    else:
        print("Id no encontrada")


def mostrar(datos):
    """Funcion para mostrar todos los juegos en la lista"""
    if not datos:
        print("Biblioteca vacía")
        return
    for juego in datos:
        print(
            "\nId: "
            + str(juego["Id"])
            + "\nTítulo: "
            + juego["Título"]
            + "\nGénero: "
            + juego["Género"]
            + "\nPlataforma: "
            + juego["Plataforma"]
            + "\nHoras de juego: "
            + str(juego["Horas de juego"])
        )


def borrar(datos):
    """Funcion para borrar un juego de la lista segun el Id"""
    if not datos:
        print("Biblioteca vacía")
        return
    try:
        idBorrar = int(input("Introduce el id del juego para borrar: "))
    except ValueError:
        print("Id no vállida")
        return
    for juego in datos:
        if idBorrar == juego["Id"]:
            print("Juego " + str(juego["Id"]) + " borrado.")
            datos.remove(juego)
            return
    else:
        print("Id de juego no encontrado")


def menu(datos):
    """Funcion principal del programa"""
    while True:
        opcion = input("""
--- GESTOR DE VIDEOJUEGOS ---
1. Añadir videojuego
2. Buscar videojuego
3. Modificar videojuego
4. Eliminar videojuego
5. Mostrar todos los videojuegos
6. Salir
Elige una opción: """).strip()

        if opcion == "1":
            añadir(datos)
        elif opcion == "2":
            buscar(datos)
        elif opcion == "3":
            modificar(datos)
        elif opcion == "4":
            borrar(datos)
        elif opcion == "5":
            mostrar(datos)
        elif opcion == "6":
            print("Saliendo del programa...")
            break
        else:
            print("Opción no válida. Inténtalo de nuevo.")


menu(biblioteca)
