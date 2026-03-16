import tkinter as tk
from tkinter import ttk, messagebox
from servicios.garaje_servicio import GarajeServicio
from modelos.vehiculo import Vehiculo

class GarajeApp:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Gestión de Garaje")
        self.root.geometry("680x520")
        self.root.resizable(False, False)

        self.servicio = GarajeServicio()

        self._crear_widgets()
        self._actualizar_lista()

    def _crear_widgets(self):
        # ── Título ───────────────────────────────────────────────
        tk.Label(
            self.root,
            text="Registro de Vehículos - Garaje",
            font=("Helvetica", 16, "bold"),
            pady=10
        ).pack()

        # ── Frame del formulario ─────────────────────────────────
        frame_form = tk.Frame(self.root, padx=20, pady=10)
        frame_form.pack(fill="x")

        # Placa
        tk.Label(frame_form, text="Placa:").grid(row=0, column=0, sticky="e", pady=5, padx=5)
        self.entry_placa = tk.Entry(frame_form, width=20, font=("Arial", 11))
        self.entry_placa.grid(row=0, column=1, sticky="w", pady=5)

        # Marca
        tk.Label(frame_form, text="Marca:").grid(row=1, column=0, sticky="e", pady=5, padx=5)
        self.entry_marca = tk.Entry(frame_form, width=30, font=("Arial", 11))
        self.entry_marca.grid(row=1, column=1, sticky="w", pady=5)

        # Propietario
        tk.Label(frame_form, text="Propietario:").grid(row=2, column=0, sticky="e", pady=5, padx=5)
        self.entry_propietario = tk.Entry(frame_form, width=40, font=("Arial", 11))
        self.entry_propietario.grid(row=2, column=1, sticky="w", pady=5)

        # Botones
        frame_botones = tk.Frame(self.root, pady=15)
        frame_botones.pack()

        tk.Button(
            frame_botones,
            text="Agregar Vehículo",
            command=self.agregar_vehiculo,
            font=("Arial", 11, "bold"),
            bg="#4CAF50",
            fg="white",
            width=18
        ).pack(side="left", padx=10)

        tk.Button(
            frame_botones,
            text="Limpiar Campos",
            command=self.limpiar_campos,
            font=("Arial", 11),
            bg="#f44336",
            fg="white",
            width=18
        ).pack(side="left", padx=10)

        # ── Tabla (Treeview) ─────────────────────────────────────
        frame_tabla = tk.Frame(self.root, padx=20, pady=10)
        frame_tabla.pack(fill="both", expand=True)

        columnas = ("placa", "marca", "propietario")
        self.tree = ttk.Treeview(frame_tabla, columns=columnas, show="headings", height=12)

        self.tree.heading("placa", text="Placa")
        self.tree.heading("marca", text="Marca")
        self.tree.heading("propietario", text="Propietario")

        self.tree.column("placa", width=100, anchor="center")
        self.tree.column("marca", width=180)
        self.tree.column("propietario", width=280)

        self.tree.pack(fill="both", expand=True)

        # Scrollbar
        scrollbar = ttk.Scrollbar(frame_tabla, orient="vertical", command=self.tree.yview)
        scrollbar.pack(side="right", fill="y")
        self.tree.configure(yscrollcommand=scrollbar.set)

        # Etiqueta de total
        self.lbl_total = tk.Label(self.root, text="Vehículos registrados: 0", font=("Arial", 10))
        self.lbl_total.pack(pady=8)

    def agregar_vehiculo(self):
        placa = self.entry_placa.get()
        marca = self.entry_marca.get()
        propietario = self.entry_propietario.get()

        exito, mensaje = self.servicio.agregar_vehiculo(placa, marca, propietario)

        if exito:
            messagebox.showinfo("Éxito", mensaje)
            self._actualizar_lista()
            self.limpiar_campos()
        else:
            messagebox.showwarning("Atención", mensaje)

    def limpiar_campos(self):
        self.entry_placa.delete(0, tk.END)
        self.entry_marca.delete(0, tk.END)
        self.entry_propietario.delete(0, tk.END)
        self.entry_placa.focus()

    def _actualizar_lista(self):
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Llenar con datos actuales
        for vehiculo in self.servicio.obtener_todos():
            self.tree.insert("", tk.END, values=(
                vehiculo.placa,
                vehiculo.marca,
                vehiculo.propietario
            ))

        # Actualizar contador
        total = self.servicio.cantidad_vehiculos()
        self.lbl_total.config(text=f"Vehículos registrados: {total}")