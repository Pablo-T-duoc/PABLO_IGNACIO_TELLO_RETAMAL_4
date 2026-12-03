def mostrar_menu():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Registrar mascota")
    print("2. Consultar mascota")
    print("3. Dar baja mascota")
    print("4. Actualizar estado")
    print("5. Listar mascotas")
    print("6. Salir")
    print("=====================================")


def LeerOpcion():
    while True:
        try:
            Opcion = int(input("Elige una opción del 1 al 6: "))
        except ValueError:
            print("Ingresa un número entero.")
            continue
        if 1 <= Opcion <= 6:
            return Opcion
        print("La opción debe estar entre 1 y 6.")

def ValidacionApodo(Apodo):
    return isinstance(Apodo, str) and len(Apodo.strip()) > 0

def ValidacionMeses(Meses):
    return isinstance(Meses, str) and not isinstance(Meses, bool) and Meses >= 2

def ValidacionTemperatura(Temperatura):
    return (
        isinstance(Temperatura), (int, float) and not isinstance (Temperatura, bool) and Temperatura > 30.0
    )

def RegistroMascotas(Mascotas):
    Apodo = int(input("Ingrese el apodo de su mascota."))
    try:
        Meses = int(input("Ingrese la edad de su mascota en meses."))
    except ValueError:
        print("Error001")
        return

    try:
        Temperatura = float(input("Ingrese la temperatura de su mascota."))
    except ValueError:
        print("Error002")

    if not ValidacionApodo(Apodo):
        print("Error 003")
        return

    if not ValidacionMeses(Meses):
        print("Error 004")
        return

    if not ValidacionTemperatura(Temperatura):
        print("Error 005")
        return

    Mascota = {
"Apodo": Apodo.strip(),
"Meses": Meses, 
"Temperatura": float(Temperatura),
"Vacunado": False,
}

    Mascotas.append(Mascota)
    print("Mascota registrada")

def BuscarMascota(Mascotas, BusquedaApodo):
    for Indice, Mascota in enumerate(Mascotas):
        if Mascota['Apodo'] == BusquedaApodo:
            return Indice
    return -1
def ConsultarMascota(Mascotas):

    Apodo = input("ingrese apodo a buscar")
    Poscicion = BuscarMascota(Mascotas, Apodo)

    if Poscicion != -1:

        Mascota = Mascotas[Poscicion]
        Estado ="VACUNADO" if Mascota["vacunado"] else "PENDIENTE VACUNA"

        print(f"""
    Apodo: {Mascota['Apodo']}
    Meses: {Mascota['Meses']}
    Temperatura: {Mascota['Temperatura']}
    Estado: {Mascota[Estado]}
    """)
    else:
        print(f"No exite {Apodo}")

def DarDeBaja(Mascotas):
    Apodo = input("Diga el apodo de la mascota a dar baja: ")
    Posicion = BuscarMascota(Mascotas, Apodo)

    if Posicion != -1:
        Eliminada = Mascotas.pop(Posicion)
        print("Las mascota ha sido eliminada")
    else:
        print("La mascota con ese nombre no existe")

def ActualizarMenu(Mascotas):
    print("help")

def ListarMascotas(Mascotas):
    print("help")


def main():
    Mascota = []

    while True:
        mostrar_menu()
        Opcion = LeerOpcion()
        if Opcion == 1:
            RegistroMascotas(Mascota)
        elif Opcion == 2:
            ConsultarMascota(Mascota)
        elif Opcion == 3:
            DarDeBaja(Mascota)
        elif Opcion == 4:
            ActualizarMenu(Mascota)
        elif Opcion == 5:
            ListarMascotas(Mascota)
        elif Opcion == 6:
            print("Gracias por utilizar el sistema veterinario. ¡Hasta pronto!")
            break


if __name__ == "__main__":
    main()