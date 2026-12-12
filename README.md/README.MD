# Comparación entre Programación Tradicional y Programación Orientada a Objetos (POO)

* **Estudiante:** [Alejandro Carrasco]
* **Asignatura:** Programación Orientada a Objetos
* **Actividad:** Tarea Semana 3

## Descripción del Proyecto
Este repositorio contiene dos soluciones desarrolladas en Python para un sistema básico de gestión de mascotas (registro y visualización de nombre, especie y edad), implementadas bajo dos paradigmas distintos:

1. **Programación Tradicional (`programacion_tradicional/tradicional.py`):** Resuelve el problema mediante el uso secuencial de variables y funciones independientes, sin utilizar clases ni objetos.
2. **Programación Orientada a Objetos (`programacion_poo/`):** Modela la entidad mediante la clase `Mascota` (`mascota.py`) con atributos y métodos propios, instanciando múltiples objetos desde el archivo principal (`main.py`).

## Reflexión sobre las diferencias encontradas
Al desarrollar ambas soluciones, se evidencia que la **Programación Tradicional** separa los datos (variables) de las acciones (funciones), lo que funciona bien en programas cortos, pero dificulta el manejo cuando se requiere gestionar múltiples entidades simultáneamente. 

Por otro lado, la **Programación Orientada a Objetos (POO)** agrupa tanto los datos (atributos) como el comportamiento (métodos) dentro de una misma unidad llamada clase. Esto facilita la abstracción, permite crear múltiples objetos independientes con poco código repetido y ofrece una estructura mucho más ordenada, modular y fácil de mantener o escalar.