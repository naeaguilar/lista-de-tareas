import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        # Entrada
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        # Evento teclado (ENTER)
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        # Lista
        self.lista = tk.Listbox(root, width=50)
        self.lista.pack(pady=10)

        # Evento doble clic (ratón)
        self.lista.bind("<Double-1>", self.marcar_completada_evento)

        # Botones
        btn_agregar = tk.Button(root, text="Añadir Tarea", command=self.agregar_tarea)
        btn_agregar.pack(pady=5)

        btn_completar = tk.Button(root, text="Marcar Completada", command=self.marcar_completada)
        btn_completar.pack(pady=5)

        btn_eliminar = tk.Button(root, text="Eliminar", command=self.eliminar_tarea)
        btn_eliminar.pack(pady=5)

    # =========================
    # EVENTOS
    # =========================

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def marcar_completada_evento(self, event):
        self.marcar_completada()

    # =========================
    # FUNCIONES
    # =========================

    def agregar_tarea(self):
        texto = self.entry.get()
        if texto == "":
            messagebox.showwarning("Aviso", "Escribe una tarea")
            return

        self.servicio.agregar_tarea(texto)
        self.entry.delete(0, tk.END)
        self.actualizar_lista()

    def marcar_completada(self):
        seleccion = self.lista.curselection()
        if not seleccion:
            return

        index = seleccion[0]
        tarea = self.servicio.obtener_tareas()[index]
        self.servicio.completar_tarea(tarea.id)
        self.actualizar_lista()

    def eliminar_tarea(self):
        seleccion = self.lista.curselection()
        if not seleccion:
            return

        index = seleccion[0]
        tarea = self.servicio.obtener_tareas()[index]
        self.servicio.eliminar_tarea(tarea.id)
        self.actualizar_lista()

    def actualizar_lista(self):
        self.lista.delete(0, tk.END)

        for tarea in self.servicio.obtener_tareas():
            texto = tarea.descripcion

            # Feedback visual
            if tarea.completada:
                texto = "[Hecho] " + texto

            self.lista.insert(tk.END, texto)