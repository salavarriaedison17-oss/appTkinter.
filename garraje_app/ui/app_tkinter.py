import tkinter as tk
from tkinter import ttk
from modelos.vehiculo import Vehiculo
from servicios.garaje_servicio import GarajeServicio


class AppGaraje:

    def __init__(self, root):

        self.root = root
        self.root.title("Sistema Básico de Gestión de Garaje")

        self.servicio = GarajeServicio()

        # Etiquetas
        tk.Label(root, text="Placa").grid(row=0, column=0)
        tk.Label(root, text="Marca").grid(row=1, column=0)
        tk.Label(root, text="Propietario").grid(row=2, column=0)

        # Campos de texto
        self.placa_entry = tk.Entry(root)
        self.marca_entry = tk.Entry(root)
        self.propietario_entry = tk.Entry(root)

        self.placa_entry.grid(row=0, column=1)
        self.marca_entry.grid(row=1, column=1)
        self.propietario_entry.grid(row=2, column=1)

        # Botones
        boton_agregar = tk.Button(root, text="Agregar Vehículo", command=self.agregar_vehiculo)
        boton_agregar.grid(row=3, column=0)

        boton_limpiar = tk.Button(root, text="Limpiar", command=self.limpiar_campos)
        boton_limpiar.grid(row=3, column=1)

        # Tabla
        self.tabla = ttk.Treeview(root, columns=("placa", "marca", "propietario"), show="headings")

        self.tabla.heading("placa", text="Placa")
        self.tabla.heading("marca", text="Marca")
        self.tabla.heading("propietario", text="Propietario")

        self.tabla.grid(row=4, column=0, columnspan=2)

    def agregar_vehiculo(self):

        placa = self.placa_entry.get()
        marca = self.marca_entry.get()
        propietario = self.propietario_entry.get()

        vehiculo = Vehiculo(placa, marca, propietario)

        self.servicio.agregar_vehiculo(vehiculo)

        self.actualizar_tabla()

        self.limpiar_campos()

    def actualizar_tabla(self):

        for fila in self.tabla.get_children():
            self.tabla.delete(fila)

        for v in self.servicio.listar_vehiculos():
            self.tabla.insert("", "end", values=(v.placa, v.marca, v.propietario))

    def limpiar_campos(self):

        self.placa_entry.delete(0, tk.END)
        self.marca_entry.delete(0, tk.END)
        self.propietario_entry.delete(0, tk.END)