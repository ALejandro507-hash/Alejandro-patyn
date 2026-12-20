# Sistema de Gestión de Restaurante (POO en Python)

**Estudiante:** [Jose Alejandro Carrasco Marcillo]  
**Asignatura:** Programación Orientada a Objetos — Semana 4  

## Descripción del sistema
Este proyecto implementa un sistema básico de gestión para un restaurante aplicando los principios de la Programación Orientada a Objetos (POO) en Python. Permite registrar platos o bebidas dentro de un menú, gestionar clientes con sus mesas asignadas y visualizar toda la información de forma organizada por consola.

## Estructura del proyecto
El proyecto está dividido en paquetes y módulos para separar responsabilidades:

* `restaurante_app/modelos/producto.py`: Define la clase `Producto` con sus atributos (`codigo`, `nombre`, `categoria`, `precio`), métodos de actualización y el método especial `__str__()`.
* `restaurante_app/modelos/cliente.py`: Define la clase `Cliente` con sus datos básicos (`cedula`, `nombre`, `mesa`) y métodos de gestión.
* `restaurante_app/servicios/restaurante.py`: Contiene la clase `Restaurante`, encargada de administrar las listas de productos y clientes mediante métodos de registro y consulta.
* `restaurante_app/main.py`: Archivo principal de arranque que importa los módulos, crea instancias de las clases y ejecuta el flujo del programa.

## Reflexión sobre la modularización y separación de responsabilidades
Dividir un proyecto en módulos (como `modelos` y `servicios`) facilita el orden, la lectura y el mantenimiento del código. Al separar la definición de los datos (modelos) de la lógica que los administra (servicios), cada archivo cumple una función única y clara; esto permite corregir errores o agregar nuevas características en el futuro sin afectar al resto del programa.