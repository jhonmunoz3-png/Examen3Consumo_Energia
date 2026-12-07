import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import csv
import subprocess
import os
import math

class Interfaz:

    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Análisis de consumo de energía")
        self.ventana.geometry("1050x780")

        self.archivo = ""
        self.matriz = []
        self.selecciones = {}

        titulo = ttk.Label(
            ventana,
            text="ANÁLISIS DE CONSUMO DE ENERGÍA",
            font=("Arial", 17, "bold")
        )
        titulo.pack(pady=10)

        # Pestañas principales
        self.pestanas = ttk.Notebook(ventana)
        self.pestanas.pack(fill="both", expand=True, padx=10, pady=10)

        self.tab_general = ttk.Frame(self.pestanas)
        self.tab_indexadores = ttk.Frame(self.pestanas)

        self.pestanas.add(self.tab_general, text="Cálculo general")
        self.pestanas.add(self.tab_indexadores, text="Indexadores")

        self.crear_pestana_general()
        self.crear_pestana_indexadores()

    # ---------------------------------------------------------
    # PESTAÑA 1: CÁLCULO GENERAL
    # ---------------------------------------------------------

    def crear_pestana_general(self):

        marco = ttk.Frame(self.tab_general, padding=12)
        marco.pack(fill="both", expand=True)

        ttk.Label(
            marco,
            text="Datos del modelo",
            font=("Arial", 12, "bold")
        ).pack(anchor="w", pady=5)

        parametros = ttk.Frame(marco)
        parametros.pack(anchor="w", pady=5)

        ttk.Label(parametros, text="Duración Δt (horas):").grid(
            row=0, column=0, padx=5, pady=5
        )

        self.entrada_tiempo = ttk.Entry(parametros, width=12)
        self.entrada_tiempo.grid(row=0, column=1, padx=5)
        self.entrada_tiempo.insert(0, "1")

        ttk.Label(parametros, text="Tarifa (COP/kWh):").grid(
            row=0, column=2, padx=5, pady=5
        )

        self.entrada_tarifa = ttk.Entry(parametros, width=12)
        self.entrada_tarifa.grid(row=0, column=3, padx=5)
        self.entrada_tarifa.insert(0, "800")

        ttk.Button(
            marco,
            text="Seleccionar archivo CSV o TXT",
            command=self.seleccionar_archivo
        ).pack(anchor="w", pady=8)

        self.etiqueta_archivo = ttk.Label(
            marco,
            text="No se ha seleccionado ningún archivo"
        )
        self.etiqueta_archivo.pack(anchor="w", pady=5)

        botones = ttk.Frame(marco)
        botones.pack(anchor="w", pady=8)

        ttk.Button(
            botones,
            text="Calcular consumo total",
            command=self.calcular_general
        ).pack(side="left", padx=5)

        ttk.Button(
            botones,
            text="Exportar resultados",
            command=self.exportar_resultados
        ).pack(side="left", padx=5)

        ttk.Button(
            botones,
            text="Mostrar gráfica",
            command=self.mostrar_grafica
        ).pack(side="left", padx=5)

        ttk.Label(
            marco,
            text="Resultados:",
            font=("Arial", 12, "bold")
        ).pack(anchor="w", pady=5)

        self.area_general = tk.Text(marco, height=22, width=115)
        self.area_general.pack(fill="both", expand=True)

    def crear_pestana_indexadores(self):

        marco = ttk.Frame(self.tab_indexadores, padding=10)
        marco.pack(fill="both", expand=True)

        ttk.Label(
            marco,
            text="Operaciones de indexación",
            font=("Arial", 13, "bold")
        ).pack(anchor="w", pady=5)

        # INDEXADOR 1
        grupo1 = ttk.LabelFrame(
            marco,
            text="INDEXADOR 1 - Selección de filas y columnas",
            padding=8
        )
        grupo1.pack(fill="x", pady=5)

        ttk.Label(grupo1, text="Filas (ejemplo: 0,2):").grid(
            row=0, column=0, padx=5, pady=5
        )

        self.filas_explicitas = ttk.Entry(grupo1, width=20)
        self.filas_explicitas.grid(row=0, column=1, padx=5)
        self.filas_explicitas.insert(0, "0,2")

        ttk.Label(grupo1, text="Columnas (ejemplo: 0,2):").grid(
            row=0, column=2, padx=5, pady=5
        )

        self.columnas_explicitas = ttk.Entry(grupo1, width=20)
        self.columnas_explicitas.grid(row=0, column=3, padx=5)
        self.columnas_explicitas.insert(0, "0,2")

        ttk.Button(
            grupo1,
            text="Ejecutar indexador 1",
            command=self.indexador1
        ).grid(row=0, column=4, padx=8)

        # INDEXADOR 2
        grupo2 = ttk.LabelFrame(
            marco,
            text="INDEXADOR 2 - Corte o slice",
            padding=8
        )
        grupo2.pack(fill="x", pady=5)

        ttk.Label(grupo2, text="Inicio:").grid(
            row=0, column=0, padx=5, pady=5
        )

        self.corte_inicio = ttk.Entry(grupo2, width=8)
        self.corte_inicio.grid(row=0, column=1, padx=5)
        self.corte_inicio.insert(0, "0")

        ttk.Label(grupo2, text="Fin (excluido):").grid(
            row=0, column=2, padx=5, pady=5
        )

        self.corte_fin = ttk.Entry(grupo2, width=8)
        self.corte_fin.grid(row=0, column=3, padx=5)
        self.corte_fin.insert(0, "4")

        ttk.Label(grupo2, text="Paso:").grid(
            row=0, column=4, padx=5, pady=5
        )

        self.corte_paso = ttk.Entry(grupo2, width=8)
        self.corte_paso.grid(row=0, column=5, padx=5)
        self.corte_paso.insert(0, "2")

        ttk.Button(
            grupo2,
            text="Ejecutar indexador 2",
            command=self.indexador2
        ).grid(row=0, column=6, padx=8)

        # INDEXADOR 3
        grupo3 = ttk.LabelFrame(
            marco,
            text="INDEXADOR 3 - Máscara booleana",
            padding=8
        )
        grupo3.pack(fill="x", pady=5)

        ttk.Label(grupo3, text="Umbral de potencia (W):").grid(
            row=0, column=0, padx=5, pady=5
        )

        self.umbral = ttk.Entry(grupo3, width=12)
        self.umbral.grid(row=0, column=1, padx=5)
        self.umbral.insert(0, "350")

        ttk.Label(grupo3, text="Columnas (ejemplo: 0,1,2):").grid(
            row=0, column=2, padx=5, pady=5
        )

        self.columnas_mascara = ttk.Entry(grupo3, width=18)
        self.columnas_mascara.grid(row=0, column=3, padx=5)
        self.columnas_mascara.insert(0, "0,1,2")

        ttk.Button(
            grupo3,
            text="Ejecutar indexador 3",
            command=self.indexador3
        ).grid(row=0, column=4, padx=8)

        # INDEXADOR 4
        grupo4 = ttk.LabelFrame(
            marco,
            text="INDEXADOR 4 - Comparación de dos selecciones",
            padding=8
        )
        grupo4.pack(fill="x", pady=5)

        ttk.Label(
            grupo4,
            text="Primero ejecuta dos indexadores. Después selecciona cuáles comparar."
        ).pack(anchor="w", pady=4)

        seleccion = ttk.Frame(grupo4)
        seleccion.pack(anchor="w", pady=5)

        ttk.Label(seleccion, text="Primera selección:").grid(
            row=0, column=0, padx=5
        )

        self.comparar_a = ttk.Combobox(
            seleccion, width=25, state="readonly"
        )
        self.comparar_a.grid(row=0, column=1, padx=5)

        ttk.Label(seleccion, text="Segunda selección:").grid(
            row=0, column=2, padx=5
        )

        self.comparar_b = ttk.Combobox(
            seleccion, width=25, state="readonly"
        )
        self.comparar_b.grid(row=0, column=3, padx=5)

        ttk.Button(
            seleccion,
            text="Comparar selecciones",
            command=self.indexador4
        ).grid(row=0, column=4, padx=8)

        ttk.Label(
            marco,
            text="Resultados de los indexadores:",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=5)

        self.area_indexadores = tk.Text(marco, height=19, width=120)
        self.area_indexadores.pack(fill="both", expand=True)


    def seleccionar_archivo(self):

        ruta = filedialog.askopenfilename(
            filetypes=[
                ("Archivos CSV o TXT", "*.csv *.txt"),
                ("Todos los archivos", "*.*")
            ]
        )

        if ruta:
            self.archivo = ruta
            self.matriz = []

            self.etiqueta_archivo.config(text=ruta)

            try:
                self.matriz = self.leer_matriz()

                filas = len(self.matriz)
                columnas = len(self.matriz[0])

                mensaje = (
                    f"Archivo cargado correctamente.\n"
                    f"Filas: {filas}\n"
                    f"Columnas: {columnas}\n\n"
                    f"Equipos disponibles:\n"
                )

                for j in range(columnas):
                    mensaje += f"Índice {j} = Equipo {chr(65 + j)}\n"

                self.area_general.delete("1.0", tk.END)
                self.area_general.insert(tk.END, mensaje)

            except Exception as error:
                self.matriz = []
                messagebox.showerror("Error al cargar", str(error))


    def leer_matriz(self):

        if not self.archivo:
            raise ValueError("Primero debes seleccionar un archivo.")

        extension = os.path.splitext(self.archivo)[1].lower()

        if extension == ".csv":

            with open(
                self.archivo, "r", encoding="utf-8-sig", newline=""
            ) as archivo:

                lector = csv.reader(archivo)

                filas = [
                    [dato.strip() for dato in fila]
                    for fila in lector
                    if fila and any(dato.strip() for dato in fila)
                ]

        else:

            with open(
                self.archivo, "r", encoding="utf-8-sig"
            ) as archivo:

                filas = [
                    linea.split()
                    for linea in archivo
                    if linea.strip()
                ]

            # El formato TXT del proyecto tiene:
            # primera línea: número de filas y columnas
            # segunda línea: duración y tarifa
            # líneas restantes: matriz de potencias

            if len(filas) >= 3 and len(filas[0]) == 2:

                try:
                    numero_filas = int(filas[0][0])
                    numero_columnas = int(filas[0][1])

                    if (
                        len(filas[1]) == 2
                        and len(filas[2:]) == numero_filas
                        and all(
                            len(fila) == numero_columnas
                            for fila in filas[2:]
                        )
                    ):
                        filas = filas[2:]

                except ValueError:
                    pass

        if not filas:
            raise ValueError("La tabla está vacía.")

        matriz = []

        for fila in filas:

            valores = []

            for dato in fila:

                numero = float(dato)

                if not math.isfinite(numero) or numero < 0:
                    raise ValueError(
                        "Las potencias deben ser números finitos "
                        "mayores o iguales que cero."
                    )

                valores.append(numero)

            matriz.append(valores)

        columnas = len(matriz[0])

        if columnas == 0:
            raise ValueError("La matriz no tiene columnas.")

        if any(len(fila) != columnas for fila in matriz):
            raise ValueError("La matriz no es rectangular.")

        return matriz


    def obtener_parametros(self):

        delta_t = float(self.entrada_tiempo.get())
        tarifa = float(self.entrada_tarifa.get())

        if not math.isfinite(delta_t) or delta_t <= 0:
            raise ValueError("Δt debe ser positivo y finito.")

        if not math.isfinite(tarifa) or tarifa < 0:
            raise ValueError("La tarifa debe ser mayor o igual que cero.")

        return delta_t, tarifa

    # ---------------------------------------------------------
    # EJECUTAR EL NÚCLEO C++
    # ---------------------------------------------------------

    def ejecutar_cpp(self, matriz):

        if not matriz or not matriz[0]:
            raise ValueError("No se puede procesar una selección vacía.")

        delta_t, tarifa = self.obtener_parametros()

        filas = len(matriz)
        columnas = len(matriz[0])

        if any(len(fila) != columnas for fila in matriz):
            raise ValueError("La matriz seleccionada no es rectangular.")

        entrada = f"{filas} {columnas}\n"
        entrada += f"{delta_t} {tarifa}\n"

        for fila in matriz:
            entrada += " ".join(str(valor) for valor in fila) + "\n"

        ruta_cpp = os.path.abspath(
            os.path.join(
                os.path.dirname(__file__),
                "..",
                "cpp",
                "main.exe"
            )
        )

        if not os.path.exists(ruta_cpp):
            raise FileNotFoundError(
                "No se encontró cpp/main.exe. "
                "Comprueba que el programa C++ esté compilado."
            )

        proceso = subprocess.run(
            [ruta_cpp],
            input=entrada,
            capture_output=True,
            text=True,
            timeout=10
        )

        if proceso.returncode != 0:
            raise RuntimeError(
                "Error ejecutando C++:\n" + proceso.stderr
            )

        lineas = proceso.stdout.strip().splitlines()

        if len(lineas) < 4:
            raise ValueError(
                "La respuesta de C++ no tiene el formato esperado."
            )

        energias = [float(x) for x in lineas[0].split()]
        energia_total = float(lineas[1])
        costo_total = float(lineas[2])
        potencias = [float(x) for x in lineas[3].split()]

        if len(energias) != columnas or len(potencias) != filas:
            raise ValueError(
                "La cantidad de resultados recibidos desde C++ "
                "no coincide con la matriz."
            )

        return {
            "energias": energias,
            "energia_total": energia_total,
            "costo": costo_total,
            "potencias": potencias
        }


    def texto_resultados(self, nombre, filas, columnas, matriz, resultado):

        texto = f"\n========== {nombre} ==========\n"

        texto += f"Filas originales seleccionadas: {filas}\n"
        texto += f"Columnas originales seleccionadas: {columnas}\n"

        texto += "\nRelación de columnas y equipos:\n"

        for j in columnas:
            texto += f"Índice {j} = Equipo {chr(65 + j)}\n"

        texto += "\nSubmatriz seleccionada:\n"

        for fila in matriz:
            texto += str(fila) + "\n"

        texto += "\nEnergía por equipo:\n"

        for posicion, energia in enumerate(resultado["energias"]):
            equipo = chr(65 + columnas[posicion])
            texto += f"Equipo {equipo}: {energia:.4f} kWh\n"

        texto += (
            f"\nEnergía total: "
            f"{resultado['energia_total']:.4f} kWh\n"
        )

        texto += f"Costo total: ${resultado['costo']:.2f} COP\n"

        texto += "\nPotencia total por intervalo:\n"

        for posicion, potencia in enumerate(resultado["potencias"]):
            texto += (
                f"Fila original {filas[posicion]}: "
                f"{potencia:.2f} W\n"
            )

        return texto

    def procesar_seleccion(self, nombre, filas, columnas):

        if not self.matriz:
            raise ValueError("Primero debes cargar una matriz.")

        if not columnas:
            raise ValueError("Debe seleccionar al menos una columna.")

        numero_filas = len(self.matriz)
        numero_columnas = len(self.matriz[0])

        for i in filas:
            if i < 0 or i >= numero_filas:
                raise ValueError(f"La fila {i} está fuera de los límites.")

        for j in columnas:
            if j < 0 or j >= numero_columnas:
                raise ValueError(
                    f"La columna {j} está fuera de los límites."
                )

        # Construcción de la submatriz con las filas y columnas elegidas.
        submatriz = [
            [self.matriz[i][j] for j in columnas]
            for i in filas
        ]

        # Si no hay filas seleccionadas, el resultado matemático es cero.
        # No se envía una matriz vacía al ejecutable C++.
        # Para selecciones con filas, el cálculo sigue realizándose en C++.
        if not filas:
            resultado = {
                "energias": [0.0 for _ in columnas],
                "energia_total": 0.0,
                "costo": 0.0,
                "potencias": []
            }
        else:
            resultado = self.ejecutar_cpp(submatriz)

        self.selecciones[nombre] = {
            "filas": list(filas),
            "columnas": list(columnas),
            "matriz": submatriz,
            "resultado": resultado
        }

        texto = self.texto_resultados(
            nombre,
            filas,
            columnas,
            submatriz,
            resultado
        )

        self.area_indexadores.insert(tk.END, texto)
        self.area_indexadores.see(tk.END)

        self.actualizar_comparaciones()

    def indexador1(self):

        try:
            filas = self.leer_lista_indices(
                self.filas_explicitas.get()
            )

            columnas = self.leer_lista_indices(
                self.columnas_explicitas.get()
            )

            self.procesar_seleccion(
                "Indexador 1 - Filas y columnas",
                filas,
                columnas
            )

        except Exception as error:
            messagebox.showerror("Indexador 1", str(error))


    def indexador2(self):

        try:
            if not self.matriz:
                raise ValueError("Primero debes cargar una matriz.")

            inicio = int(self.corte_inicio.get())
            fin = int(self.corte_fin.get())
            paso = int(self.corte_paso.get())

            total_filas = len(self.matriz)

            if paso <= 0:
                raise ValueError("El paso debe ser un entero positivo.")

            if inicio < 0 or fin < 0:
                raise ValueError("Los límites no pueden ser negativos.")

            if inicio >= fin:
                raise ValueError("El inicio debe ser menor que el fin.")

            if fin > total_filas:
                raise ValueError(
                    "El fin del corte supera el número de filas."
                )

            # Corte: inicio incluido, fin excluido y paso positivo.
            filas = list(range(inicio, fin, paso))

            # El corte conserva todas las columnas.
            columnas = list(range(len(self.matriz[0])))

            self.procesar_seleccion(
                "Indexador 2 - Corte",
                filas,
                columnas
            )

        except Exception as error:
            messagebox.showerror("Indexador 2", str(error))

  
    def indexador3(self):

        try:
            if not self.matriz:
                raise ValueError("Primero debes cargar una matriz.")

            umbral = float(self.umbral.get())

            if not math.isfinite(umbral) or umbral < 0:
                raise ValueError(
                    "El umbral debe ser finito y mayor o igual que cero."
                )

            columnas = self.leer_lista_indices(
                self.columnas_mascara.get()
            )

            # La máscara se calcula sobre la matriz original.
            # Primero se suman todas las columnas de cada fila.
            # Después se seleccionan las filas que cumplen el umbral.
            filas = []

            for i, fila in enumerate(self.matriz):

                potencia_total = sum(fila)

                if potencia_total >= umbral:
                    filas.append(i)

            # Se permite que la máscara no encuentre filas.
            # En ese caso, procesar_seleccion mostrará resultados en cero.
            self.procesar_seleccion(
                "Indexador 3 - Máscara booleana",
                filas,
                columnas
            )

        except Exception as error:
            messagebox.showerror("Indexador 3", str(error))


    def actualizar_comparaciones(self):

        nombres = list(self.selecciones.keys())

        self.comparar_a["values"] = nombres
        self.comparar_b["values"] = nombres

        if len(nombres) >= 2:
            self.comparar_a.set(nombres[-2])
            self.comparar_b.set(nombres[-1])

        elif len(nombres) == 1:
            self.comparar_a.set(nombres[0])
            self.comparar_b.set("")

    def indexador4(self):

        try:
            nombre_a = self.comparar_a.get()
            nombre_b = self.comparar_b.get()

            if not nombre_a or not nombre_b:
                raise ValueError(
                    "Debes seleccionar dos operaciones para comparar."
                )

            if nombre_a == nombre_b:
                raise ValueError(
                    "Selecciona dos operaciones diferentes."
                )

            seleccion_a = self.selecciones[nombre_a]
            seleccion_b = self.selecciones[nombre_b]

            resultado_a = seleccion_a["resultado"]
            resultado_b = seleccion_b["resultado"]

            texto = "\n========== INDEXADOR 4 - COMPARACIÓN ==========\n"

            texto += f"\nPRIMERA SELECCIÓN: {nombre_a}\n"
            texto += f"Filas: {seleccion_a['filas']}\n"
            texto += f"Equipos: {seleccion_a['columnas']}\n"
            texto += (
                f"Energía: {resultado_a['energia_total']:.4f} kWh\n"
            )
            texto += f"Costo: ${resultado_a['costo']:.2f} COP\n"

            texto += f"\nSEGUNDA SELECCIÓN: {nombre_b}\n"
            texto += f"Filas: {seleccion_b['filas']}\n"
            texto += f"Equipos: {seleccion_b['columnas']}\n"
            texto += (
                f"Energía: {resultado_b['energia_total']:.4f} kWh\n"
            )
            texto += f"Costo: ${resultado_b['costo']:.2f} COP\n"

            diferencia_energia = abs(
                resultado_a["energia_total"]
                - resultado_b["energia_total"]
            )

            diferencia_costo = abs(
                resultado_a["costo"] - resultado_b["costo"]
            )

            texto += "\nDIFERENCIAS ENTRE SELECCIONES\n"
            texto += (
                f"Diferencia de energía: "
                f"{diferencia_energia:.4f} kWh\n"
            )
            texto += (
                f"Diferencia de costo: "
                f"${diferencia_costo:.2f} COP\n"
            )

            self.area_indexadores.insert(tk.END, texto)
            self.area_indexadores.see(tk.END)

        except Exception as error:
            messagebox.showerror("Indexador 4", str(error))


    def leer_lista_indices(self, texto):

        if not texto.strip():
            raise ValueError("Debes escribir al menos un índice.")

        try:
            indices = [
                int(valor.strip())
                for valor in texto.split(",")
            ]

        except ValueError:
            raise ValueError(
                "Escribe los índices como números separados por comas. "
                "Ejemplo: 0,2"
            )

        if len(indices) != len(set(indices)):
            raise ValueError("No repitas índices en la selección.")

        return indices


    def calcular_general(self):

        try:
            if not self.matriz:
                raise ValueError("Primero debes cargar un archivo.")

            filas = list(range(len(self.matriz)))
            columnas = list(range(len(self.matriz[0])))

            resultado = self.ejecutar_cpp(self.matriz)

            texto = self.texto_resultados(
                "CÁLCULO GENERAL",
                filas,
                columnas,
                self.matriz,
                resultado
            )

            self.area_general.delete("1.0", tk.END)
            self.area_general.insert(tk.END, texto)

        except Exception as error:
            messagebox.showerror("Cálculo general", str(error))


    def exportar_resultados(self):

        try:
            if not self.matriz:
                raise ValueError("Primero debes cargar una matriz.")

            resultado = self.ejecutar_cpp(self.matriz)

            ruta = filedialog.asksaveasfilename(
                defaultextension=".csv",
                filetypes=[("Archivo CSV", "*.csv")],
                initialfile="resultados_consumo.csv"
            )

            if not ruta:
                return

            with open(
                ruta, "w", encoding="utf-8", newline=""
            ) as archivo:

                escritor = csv.writer(archivo)

                escritor.writerow(["Resultado", "Valor", "Unidad"])

                for i, energia in enumerate(resultado["energias"]):
                    escritor.writerow([
                        f"Energía Equipo {chr(65 + i)}",
                        energia,
                        "kWh"
                    ])

                escritor.writerow([
                    "Energía total",
                    resultado["energia_total"],
                    "kWh"
                ])

                escritor.writerow([
                    "Costo total",
                    resultado["costo"],
                    "COP"
                ])

                for i, potencia in enumerate(resultado["potencias"]):
                    escritor.writerow([
                        f"Potencia intervalo {i}",
                        potencia,
                        "W"
                    ])

            messagebox.showinfo(
                "Exportación",
                "Los resultados se exportaron correctamente."
            )

        except Exception as error:
            messagebox.showerror("Exportación", str(error))



    def mostrar_grafica(self):

        try:
            if not self.matriz:
                raise ValueError("Primero debes cargar una matriz.")

            resultado = self.ejecutar_cpp(self.matriz)

            try:
                import matplotlib.pyplot as plt
            except ImportError:
                raise ImportError(
                    "Falta instalar Matplotlib. "
                    "En la terminal ejecuta: pip install matplotlib"
                )

            intervalos = list(range(len(resultado["potencias"])))

            plt.figure(figsize=(8, 5))
            plt.plot(
                intervalos,
                resultado["potencias"],
                marker="o"
            )

            plt.title("Potencia total por intervalo")
            plt.xlabel("Índice del intervalo")
            plt.ylabel("Potencia total (W)")
            plt.grid(True)
            plt.tight_layout()
            plt.show()

        except Exception as error:
            messagebox.showerror("Gráfica", str(error))


if __name__ == "__main__":

    ventana = tk.Tk()
    aplicacion = Interfaz(ventana)
    ventana.mainloop()
    