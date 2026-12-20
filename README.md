# Sistema de Gestión de Mascotas: Programación Tradicional vs POO

**Estudiante:** [ESCRIBE AQUÍ TU NOMBRE COMPLETO]
**Asignatura:** Programación Orientada a Objetos – Semana 3

## Descripción de los programas

Ambos programas resuelven el mismo problema: registrar y mostrar la información básica de una mascota (nombre, especie y edad).

### Programa 1: Programación Tradicional (`programacion_tradicional/tradicional.py`)
Usa únicamente variables y funciones, sin clases ni objetos. La función `registrar_mascota()` solicita los datos por teclado (validando que la edad sea un entero) y `mostrar_mascota()` los imprime de forma organizada.

Ejecución:
```bash
cd programacion_tradicional
python tradicional.py
```

### Programa 2: Programación Orientada a Objetos (`programacion_poo/`)
Separado en dos archivos:
- `mascota.py`: define la clase `Mascota` con los atributos `nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y `hacer_sonido()`.
- `main.py`: crea dos objetos de la clase `Mascota` y ejecuta sus métodos.

Ejecución:
```bash
cd programacion_poo
python main.py
```

## Estructura del repositorio

```
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Reflexión: diferencias entre Programación Tradicional y POO

En la programación tradicional los datos (nombre, especie, edad) viajan como variables sueltas y las funciones operan sobre ellas. Esto funciona bien para un caso simple, pero si se quisieran manejar varias mascotas habría que repetir variables o usar estructuras auxiliares, y cada función debe recibir todos los datos como parámetros.

En la POO los datos y el comportamiento se agrupan en una sola unidad: la clase `Mascota`. Cada objeto guarda sus propios atributos y sabe cómo mostrarse o hacer su sonido mediante métodos. Esto aporta abstracción (modelamos una mascota real con sus características esenciales), mejor organización, reutilización del código y facilidad para crecer, por ejemplo, creando más objetos o nuevas clases como `Perro` y `Gato` que hereden de `Mascota`.

En conclusión, la programación tradicional es más directa para problemas pequeños, mientras que la POO resulta más ordenada, escalable y fácil de mantener cuando el sistema crece.
