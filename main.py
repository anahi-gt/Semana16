import tkinter as tk
from tkinter import messagebox


class GestorTareas:
    def __init__(self, root):
        self.root = root
        # Título solicitado para la tarea de la semana 16
        self.root.title("Semana 16 - Manejadores de eventos")
        self.root.geometry("400x500")
        self.root.configure(bg="#f0f0f0")

        # --- Interfaz Gráfica ---
        # Título principal en la ventana
        self.label_titulo = tk.Label(root, text="Gestor de mis tareas", font=("Arial", 14, "bold"), bg="#f0f0f0")
        self.label_titulo.pack(pady=15)

        # Campo de entrada para nuevas tareas
        self.entrada_tarea = tk.Entry(root, font=("Arial", 12), width=30)
        self.entrada_tarea.pack(pady=5)
        self.entrada_tarea.focus_set()

        # Frame para organizar los botones
        self.frame_controles = tk.Frame(root, bg="#f0f0f0")
        self.frame_controles.pack(pady=15)

        # Botón para añadir tarea
        self.btn_agregar = tk.Button(self.frame_controles, text="Añadir tarea",
                                     command=self.agregar_tarea, width=15, bg="#b2d8d8")
        self.btn_agregar.grid(row=0, column=0, padx=5, pady=5)

        # Botón para marcar como completado
        self.btn_completar = tk.Button(self.frame_controles, text="Completado",
                                       command=self.completar_tarea, width=15, bg="#ffffcc")
        self.btn_completar.grid(row=0, column=1, padx=5, pady=5)

        # Botón para eliminar
        self.btn_eliminar = tk.Button(self.frame_controles, text="Eliminar",
                                      command=self.eliminar_tarea, width=15, bg="#ffcccb")
        self.btn_eliminar.grid(row=1, column=0, columnspan=2, pady=5)

        # Lista visual de tareas
        self.lista_visual = tk.Listbox(root, font=("Arial", 11), width=40, height=10)
        self.lista_visual.pack(pady=10, padx=20)

        # --- Atajos de Teclado (Eventos) ---
        self.root.bind('<Return>', lambda e: self.agregar_tarea())  # Enter para añadir
        self.root.bind('<c>', lambda e: self.completar_tarea())  # 'c' para completar
        self.root.bind('<C>', lambda e: self.completar_tarea())  # 'C' mayúscula también
        self.root.bind('<Delete>', lambda e: self.eliminar_tarea())  # Tecla Suprimir
        self.root.bind('<Escape>', lambda e: self.root.destroy())  # Salir

    # --- Funciones de Lógica ---

    def agregar_tarea(self):
        texto = self.entrada_tarea.get()
        if texto.strip():
            self.lista_visual.insert(tk.END, texto)
            self.entrada_tarea.delete(0, tk.END)
        else:
            messagebox.showwarning("Aviso", "Por favor, escribe algo primero.")

    def completar_tarea(self):
        try:
            indice = self.lista_visual.curselection()[0]
            contenido = self.lista_visual.get(indice)

            # Cambiar estado visualmente
            if " (Realizado)" not in contenido:
                self.lista_visual.delete(indice)
                self.lista_visual.insert(indice, f"{contenido} (Realizado)")
                self.lista_visual.itemconfig(indice, fg="green")
        except IndexError:
            messagebox.showwarning("Atención", "Selecciona una tarea de la lista.")

    def eliminar_tarea(self):
        try:
            indice = self.lista_visual.curselection()[0]
            self.lista_visual.delete(indice)
        except IndexError:
            messagebox.showwarning("Atención", "Selecciona qué tarea deseas borrar.")


if __name__ == "__main__":
    ventana = tk.Tk()
    app = GestorTareas(ventana)
    ventana.mainloop()