# TAREA SEMANA 4
## Organización modular de un proyecto Python aplicando POO

**Estudiante:** Darwin Abalco  
**Asignatura:** Programación Orientada a Objetos  
**Tema:** Sistema básico de gestión de restaurante

### 1. Descripción del proyecto

Este proyecto consiste en desarrollar un sistema básico de gestión de restaurante utilizando el lenguaje Python y los principios de Programación Orientada a Objetos (POO).

El sistema permite registrar productos del restaurante, como platos y bebidas, además de almacenar información de los clientes.

Se utilizan clases, objetos, constructores, atributos, métodos e importaciones para organizar el funcionamiento del programa.

### 2. Estructura del proyecto

```text
Tarea_Semana_4/
│
├── restaurante_app/
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   │
│   ├── servicios/
│   │   └── restaurante.py
│   │
│   └── main.py
│
└── README.md
```

### 3. Descripción de los archivos

- **producto.py:** contiene la clase Producto, que almacena el nombre, precio y categoría de cada producto.
- **cliente.py:** contiene la clase Cliente, que almacena el nombre, cédula y teléfono.
- **restaurante.py:** contiene la clase Restaurante, encargada de registrar productos y clientes.
- **main.py:** es el archivo principal donde se crean los objetos, se registran los datos y se ejecuta el programa.

### 4. Funcionamiento

El programa crea un restaurante llamado Delicias del Ecuador. Posteriormente registra tres productos y dos clientes.

Finalmente, muestra en la consola la información de los productos y clientes registrados.

### 5. Reflexión

La organización modular permite dividir un programa en diferentes archivos y carpetas, facilitando su comprensión y mantenimiento.

La Programación Orientada a Objetos permite representar elementos de la vida real mediante clases y objetos. Además, separar las responsabilidades de cada archivo ayuda a mantener un código más ordenado, reutilizable y fácil de modificar.

Con esta actividad comprendí la importancia de utilizar clases, métodos e importaciones para desarrollar proyectos Python de manera organizada.