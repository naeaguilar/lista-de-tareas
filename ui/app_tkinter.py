import tkinter as tk
from tkinter import messagebox
from servicios.tarea_servicio import TareaServicio


class AppTkinter:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        # =========================
        # ENTRADA
        # =========================
        self.entry = tk.Entry(root, width=40)
        self.entry.pack(pady=10)

        # Evento teclado ENTER
        self.entry.bind("<Return>", self.agregar_tarea_evento)

        # =========================
        # LISTA
        # =========================
        self.lista = tk.Listbox(root, width=50)
        self.lista.pack(pady=10)

        # Evento doble clic (mouse)
        self.lista.bind("<Double-1>", self.marcar_completada_evento)

        # =========================
        # BOTONES
        # =========================
        tk.Button(root, text="Añadir Tarea", command=self.agregar_tarea).pack(pady=5)
        tk.Button(root, text="Marcar Completada", command=self.marcar_completada).pack(pady=5)
        tk.Button(root, text="Eliminar", command=self.eliminar_tarea).pack(pady=5)

        # =========================
        # ATAJOS DE TECLADO (NUEVO)
        # =========================
        self.root.bind("c", self.marcar_completada_evento)
        self.root.bind("d", self.eliminar_evento_teclado)
        self.root.bind("<Delete>", self.eliminar_evento_teclado)
        self.root.bind("<Escape>", self.salir_app)

    # =========================
    # EVENTOS
    # =========================

    def agregar_tarea_evento(self, event):
        self.agregar_tarea()

    def marcar_completada_evento(self, event):
        self.marcar_completada()

    def eliminar_evento_teclado(self, event):
        self.eliminar_tarea()

    def salir_app(self, event):
        self.root.quit()

    # =========================
    # FUNCIONES
    # =========================

    def agregar_tarea(self):
        texto = self.entry.get()

        if texto.strip() == "":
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

        for i, tarea in enumerate(self.servicio.obtener_tareas()):
            texto = tarea.descripcion

            # Feedback visual mejorado
            if tarea.completada:
                texto = "✔ " + texto
                self.lista.insert(tk.END, texto)
                self.lista.itemconfig(i, fg="gray")
            else:
                texto = "✗ " + texto
                self.lista.insert(tk.END, texto)