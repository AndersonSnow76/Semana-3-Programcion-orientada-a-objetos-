# ---------------------------------------------------------
# Archivo: mascota.py
# Define la clase Mascota (programación orientada a objetos).
# ---------------------------------------------------------


class Mascota:
    """Clase que representa a una mascota (abstracción de una mascota real)."""

    def __init__(self, nombre, especie, edad):
        # Atributos de la clase: características de cada objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Método que muestra los datos de la mascota de forma organizada."""
        print("\n===== INFORMACIÓN DE LA MASCOTA =====")
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")
        print("=====================================")

    def hacer_sonido(self):
        """Método que muestra el sonido según la especie de la mascota."""
        sonidos = {
            "perro": "Guau guau",
            "gato": "Miau miau",
            "ave": "Pío pío",
            "conejo": "Chillido suave",
        }
        # Si la especie no está en el diccionario, se usa un sonido genérico
        sonido = sonidos.get(self.especie.lower(), "Sonido desconocido")
        print(f"{self.nombre} dice: {sonido}")
