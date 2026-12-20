# ---------------------------------------------------------
# Programa 1: Programación Tradicional
# Sistema de gestión de mascotas usando variables y funciones.
# No se utilizan clases ni objetos.
# ---------------------------------------------------------


def registrar_mascota():
    """Solicita por teclado los datos de la mascota y los devuelve."""
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie de la mascota: ")

    # Se valida que la edad sea un número entero válido
    while True:
        try:
            edad = int(input("Ingrese la edad de la mascota (años): "))
            if edad >= 0:
                break
            print("La edad no puede ser negativa.")
        except ValueError:
            print("Por favor, ingrese un número entero.")

    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra la información registrada de forma organizada."""
    print("\n===== INFORMACIÓN DE LA MASCOTA =====")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")
    print("=====================================")


def main():
    """Función principal: registra y luego muestra la mascota."""
    print("--- Sistema de gestión de mascotas (Programación Tradicional) ---")
    nombre, especie, edad = registrar_mascota()
    mostrar_mascota(nombre, especie, edad)


# Punto de entrada del programa
if __name__ == "__main__":
    main()
