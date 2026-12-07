
# Sistema de análisis de consumo de energía eléctrica

## 1. Descripción del proyecto

Este proyecto consiste en desarrollar una aplicación que permite analizar el consumo de energía eléctrica de diferentes equipos a partir de una matriz de potencias.

El sistema permite ingresar el intervalo de tiempo y la tarifa eléctrica para calcular la energía consumida por cada equipo, la energía total y el costo del consumo.

La aplicación utiliza Python para desarrollar la interfaz gráfica y C++ para realizar los cálculos principales.

## 2. Objetivo

Desarrollar una aplicación que permita calcular, analizar y comparar el consumo de energía eléctrica de diferentes equipos, utilizando herramientas de programación en Python y C++.

## 3. Funcionalidades principales

- Cargar matrices de datos desde archivos.
- Configurar el intervalo de tiempo en horas.
- Ingresar la tarifa eléctrica en COP/kWh.
- Calcular la energía consumida por cada equipo.
- Calcular la energía total y el costo del consumo.
- Mostrar una gráfica de la potencia total por intervalo.
- Exportar los resultados.
- Aplicar cuatro métodos de selección:
  1. Selección explícita de filas y columnas.
  2. Selección mediante slicing.
  3. Selección mediante máscara booleana.
  4. Comparación entre dos selecciones.

## 4. Tecnologías utilizadas

- **Python:** desarrollo de la interfaz gráfica y procesamiento de datos.
- **Tkinter y ttk:** construcción de la interfaz.
- **Matplotlib:** generación de gráficas.
- **C++:** implementación del núcleo de cálculo.
- **Git y GitHub:** control de versiones y almacenamiento del proyecto.

## 5. Estructura del proyecto

- `cpp/`: contiene el código fuente y el ejecutable de C++.
- `python/`: contiene el archivo de la interfaz gráfica.
- `datos/`: contiene los archivos de entrada.
- `evidencias/`: contiene las capturas de las pruebas realizadas.
- `documentacion/`: contiene los documentos del proyecto.
- `README.md`: contiene la descripción y las instrucciones del proyecto.

## 6. Requisitos

- Tener Python instalado.
- Tener un compilador de C++ compatible.
- Tener instalada la biblioteca Matplotlib.

Para instalar Matplotlib, ejecutar:

```bash
pip install matplotlib
```

## 7. Ejecución del proyecto

Primero, se debe compilar el archivo `main.cpp` para generar el ejecutable `main.exe` dentro de la carpeta `cpp`.

Después, desde la carpeta principal del proyecto, se puede ejecutar la aplicación con:

```bash
python python/interfaz.py
```

La interfaz utiliza el ejecutable de C++ para realizar los cálculos y mostrar los resultados.

## 8. Pruebas realizadas

Se realizaron pruebas para verificar el funcionamiento de la aplicación:

- Cálculo general del consumo de energía.
- Selección explícita de filas y columnas.
- Selección mediante slicing.
- Selección mediante máscara booleana.
- Comparación entre dos selecciones.
- Prueba con un solo dato.
- Prueba de selección vacía.
- Prueba de entradas inválidas.

## 9. Autor

-Jhon Muñoz Sterling