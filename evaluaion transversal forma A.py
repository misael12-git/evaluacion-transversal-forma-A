
def validar_nombre(nombre):
    return nombre.strip() != ""


def validar_edad(edad_texto):
    try:
        edad = int(edad_texto)
        return edad > 0
    except ValueError:
        return False


def validar_nota(nota_texto):
    try:
        nota = float(nota_texto)
        return 1.0 <= nota <= 7.0
    except ValueError:
        return False


def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Agregar estudiante")
    print("2. Buscar estudiante")
    print("3. Eliminar estudiante")
    print("4. Actualizar estados")
    print("5. Mostrar estudiantes")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    while True:
        opcion_texto = input("Seleccione una opción: ")
        try:
            opcion = int(opcion_texto)
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Error: debe ingresar un número entre 1 y 6.")
        except ValueError:
            print("Error: debe ingresar un número entero válido.")


def agregar_estudiante(lista):
    nombre = input("Ingrese el nombre del estudiante: ")
    if not validar_nombre(nombre):
        print("Error: el nombre no puede estar vacío ni contener solo espacios.")
        return

    edad_texto = input("Ingrese la edad del estudiante: ")
    if not validar_edad(edad_texto):
        print("Error: la edad debe ser un número entero mayor que cero.")
        return

    nota_texto = input("Ingrese la nota del estudiante: ")
    if not validar_nota(nota_texto):
        print("Error: la nota debe ser un número decimal entre 1.0 y 7.0.")
        return

    estudiante = {
        "nombre": nombre,
        "edad": int(edad_texto),
        "nota": float(nota_texto),
        "aprobado": False
    }
    lista.append(estudiante)
    print(f"Estudiante '{nombre}' agregado correctamente.")


def buscar_estudiante(lista, nombre):
    for posicion in range(len(lista)):
        if lista[posicion]["nombre"] == nombre:
            return posicion
    return -1


def eliminar_estudiante(lista):
    nombre = input("Ingrese el nombre del estudiante a eliminar: ")
    posicion = buscar_estudiante(lista, nombre)

    if posicion != -1:
        lista.pop(posicion)
        print(f"Estudiante '{nombre}' eliminado correctamente.")
    else:
        print(f"El estudiante '{nombre}' no se encuentra registrado.")


def actualizar_estados(lista):
    for estudiante in lista:
        if estudiante["nota"] >= 4.0:
            estudiante["aprobado"] = True
        else:
            estudiante["aprobado"] = False


def mostrar_estudiantes(lista):
    actualizar_estados(lista)

    print("=== LISTA DE ESTUDIANTES ===")
    print()

    if len(lista) == 0:
        print("No hay estudiantes registrados.")
        return

    for estudiante in lista:
        estado = "APROBADO" if estudiante["aprobado"] else "REPROBADO"
        print(f"Nombre: {estudiante['nombre']}")
        print(f"Edad: {estudiante['edad']}")
        print(f"Nota: {estudiante['nota']}")
        print(f"Estado: {estado}")
        print("*" * 45)


def main():
    lista_estudiantes = []

    while True:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_estudiante(lista_estudiantes)

        elif opcion == 2:
            nombre = input("Ingrese el nombre del estudiante a buscar: ")
            posicion = buscar_estudiante(lista_estudiantes, nombre)
            if posicion != -1:
                estudiante = lista_estudiantes[posicion]
                print(f"Estudiante encontrado en la posición {posicion}:")
                print(f"Nombre: {estudiante['nombre']}")
                print(f"Edad: {estudiante['edad']}")
                print(f"Nota: {estudiante['nota']}")
                estado = "APROBADO" if estudiante["aprobado"] else "REPROBADO"
                print(f"Estado: {estado}")
            else:
                print(f"El estudiante '{nombre}' no se encuentra registrado.")

        elif opcion == 3:
            eliminar_estudiante(lista_estudiantes)

        elif opcion == 4:
            actualizar_estados(lista_estudiantes)
            print("Estados actualizados correctamente.")

        elif opcion == 5:
            mostrar_estudiantes(lista_estudiantes)

        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto")
            break

        print()


if __name__ == "__main__":
    main()