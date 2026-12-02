import tkinter as tk
from tkinter import messagebox

from models.conexion import mysql_disponible
from views.formulario import iniciar_formulario


def main():

    if not mysql_disponible():

        ventana = tk.Tk()
        ventana.withdraw()

        messagebox.showerror(
            "Falta una dependencia",
            "Instala mysql-connector-python.\n\n"
            "Ejecuta en la terminal:\n"
            "py -m pip install -r requirements.txt"
        )

        ventana.destroy()
        return

    iniciar_formulario()


if __name__ == "__main__":
    main()