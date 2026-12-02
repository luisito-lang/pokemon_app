from datetime import date
from decimal import Decimal
import tkinter as tk
from tkinter import ttk, messagebox

from controllers.tarjeta import (
    ErrorValidacion,
    TIPOS,
    RAREZAS,
    validar_datos,
    obtener_registros,
    registrar_tarjeta,
    actualizar_tarjeta,
    eliminar_tarjeta
)


class AplicacionPersonajes:

    def __init__(self, root):

        self.root = root
        self.root.title("Registro de personajes | Administrador Python")
        self.root.geometry("1480x900")
        self.root.minsize(1120, 740)
        self.root.configure(bg="#f3f6fb")

        self.registros = []
        self.id_seleccionado = None

        self.vars = {
            "id": tk.StringVar(),
            "nombre": tk.StringVar(),
            "tipo": tk.StringVar(),
            "vida": tk.StringVar(),
            "ataque": tk.StringVar(),
            "defensa": tk.StringVar(),
            "rareza": tk.StringVar(),
            "precio": tk.StringVar(),
            "imagen": tk.StringVar(),
            "fecha_registro": tk.StringVar(
                value=date.today().isoformat()
            ),
            "busqueda": tk.StringVar()
        }

        self._configurar_estilos()
        self._construir_interfaz()
        self.cargar_registros(mostrar_error=False)

    # ----------------------------------
    # ESTILOS
    # ----------------------------------

    def _configurar_estilos(self):

        style = ttk.Style()

        try:
            style.theme_use("clam")
        except tk.TclError:
            pass

        style.configure("TFrame", background="#f3f6fb")
        style.configure("Panel.TFrame", background="#ffffff")

        style.configure(
            "TLabel",
            background="#ffffff",
            foreground="#34415b",
            font=("Segoe UI", 9)
        )

        style.configure(
            "Titulo.TLabel",
            background="#26345f",
            foreground="#ffffff",
            font=("Segoe UI", 22, "bold")
        )

        style.configure(
            "Subtitulo.TLabel",
            background="#26345f",
            foreground="#dce2ff",
            font=("Segoe UI", 10)
        )

        style.configure(
            "Seccion.TLabel",
            background="#ffffff",
            foreground="#283452",
            font=("Segoe UI", 13, "bold")
        )

        style.configure(
            "Ayuda.TLabel",
            background="#ffffff",
            foreground="#7b879c",
            font=("Segoe UI", 8)
        )

        style.configure(
            "Estado.TLabel",
            background="#26345f",
            foreground="#e7eaff",
            font=("Segoe UI", 9)
        )

        style.configure("TEntry", padding=7)
        style.configure("TCombobox", padding=7)

        style.configure(
            "TButton",
            padding=(12, 8),
            font=("Segoe UI", 9, "bold")
        )

        style.configure(
            "Primary.TButton",
            background="#5b63d9",
            foreground="#ffffff"
        )

        style.map(
            "Primary.TButton",
            background=[("active", "#454dc0")]
        )

        style.configure(
            "Success.TButton",
            background="#23836d",
            foreground="#ffffff"
        )

        style.configure(
            "Danger.TButton",
            background="#c94e62",
            foreground="#ffffff"
        )

        style.configure(
            "Treeview",
            rowheight=29,
            font=("Segoe UI", 9),
            background="#ffffff",
            fieldbackground="#ffffff"
        )

        style.configure(
            "Treeview.Heading",
            font=("Segoe UI", 9, "bold"),
            background="#edf0f8",
            foreground="#44516b",
            padding=8
        )

    # ----------------------------------
    # INTERFAZ PRINCIPAL
    # ----------------------------------

    def _construir_interfaz(self):

        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(1, weight=1)

        header = tk.Frame(
            self.root,
            bg="#26345f",
            padx=28,
            pady=20
        )

        header.grid(row=0, column=0, sticky="ew")
        header.columnconfigure(0, weight=1)

        ttk.Label(
            header,
            text="✦  REGISTRO DE PERSONAJES",
            style="Titulo.TLabel"
        ).grid(row=0, column=0, sticky="w")

        ttk.Label(
            header,
            text="ADMINISTRACIÓN DE PERSONAJES · PYTHON + MYSQL · pokemon_db.tarjetas",
            style="Subtitulo.TLabel"
        ).grid(row=1, column=0, sticky="w", pady=(5, 0))

        self.estado_db = ttk.Label(
            header,
            text="Conectando con MySQL...",
            style="Estado.TLabel"
        )

        self.estado_db.grid(
            row=0,
            column=1,
            rowspan=2,
            padx=(20, 0),
            sticky="e"
        )

        main = ttk.Frame(
            self.root,
            padding=(22, 18, 22, 18)
        )

        main.grid(row=1, column=0, sticky="nsew")
        main.columnconfigure(0, weight=1)
        main.rowconfigure(1, weight=1)

        self._construir_formulario(main)
        self._construir_tabla(main)

        footer = tk.Frame(
            self.root,
            bg="#f3f6fb",
            padx=22,
            pady=7
        )

        footer.grid(row=2, column=0, sticky="ew")

        tk.Label(
            footer,
            text="Aplicación de escritorio hecha con Python y Tkinter.",
            bg="#f3f6fb",
            fg="#8c97a9",
            font=("Segoe UI", 8)
        ).pack(side="left")

        tk.Label(
            footer,
            text="Base de datos: pokemon_db | Tabla: tarjetas",
            bg="#f3f6fb",
            fg="#65718a",
            font=("Segoe UI", 8, "bold")
        ).pack(side="right")

    # ----------------------------------
    # CREAR CAMPOS
    # ----------------------------------

    def _crear_campo(
        self,
        parent,
        texto,
        variable,
        row,
        column,
        width=22,
        values=None,
        colspan=1,
        readonly=False
    ):

        cont = ttk.Frame(
            parent,
            style="Panel.TFrame",
            padding=(5, 3)
        )

        cont.grid(
            row=row,
            column=column,
            columnspan=colspan,
            sticky="ew",
            padx=4,
            pady=3
        )

        ttk.Label(
            cont,
            text=texto
        ).pack(anchor="w", pady=(0, 4))

        if values is not None:

            widget = ttk.Combobox(
                cont,
                textvariable=variable,
                values=values,
                state="readonly",
                width=width
            )

        else:

            state = "readonly" if readonly else "normal"

            widget = ttk.Entry(
                cont,
                textvariable=variable,
                width=width,
                state=state
            )

        widget.pack(fill="x")

        return widget

    # ----------------------------------
    # FORMULARIO
    # ----------------------------------

    def _construir_formulario(self, parent):

        panel = ttk.Frame(
            parent,
            style="Panel.TFrame",
            padding=16
        )

        panel.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 14)
        )

        for i in range(4):
            panel.columnconfigure(i, weight=1)

        cabecera = ttk.Frame(
            panel,
            style="Panel.TFrame"
        )

        cabecera.grid(
            row=0,
            column=0,
            columnspan=4,
            sticky="ew",
            pady=(0, 7)
        )

        ttk.Label(
            cabecera,
            text="Datos del personaje",
            style="Seccion.TLabel"
        ).pack(side="left")

        ttk.Label(
            cabecera,
            text="Los campos marcados con * son obligatorios. El ID es automático.",
            style="Ayuda.TLabel"
        ).pack(side="left", padx=12)

        self._crear_campo(
            panel, "ID (automático)", self.vars["id"],
            1, 0, readonly=True
        )

        self._crear_campo(
            panel, "Nombre *", self.vars["nombre"],
            1, 1, width=30
        )

        self._crear_campo(
            panel, "Tipo *", self.vars["tipo"],
            1, 2, values=TIPOS
        )

        self._crear_campo(
            panel, "Fecha de registro * (AAAA-MM-DD)",
            self.vars["fecha_registro"],
            1, 3
        )

        self._crear_campo(
            panel, "Vida *", self.vars["vida"],
            2, 0
        )

        self._crear_campo(
            panel, "Ataque *", self.vars["ataque"],
            2, 1
        )

        self._crear_campo(
            panel, "Defensa *", self.vars["defensa"],
            2, 2
        )

        self._crear_campo(
            panel, "Rareza *", self.vars["rareza"],
            2, 3, values=RAREZAS
        )

        self._crear_campo(
            panel, "Precio *", self.vars["precio"],
            3, 0
        )

        self._crear_campo(
            panel, "Imagen (URL)", self.vars["imagen"],
            3, 1, colspan=3
        )

        descripcion_frame = ttk.Frame(
            panel,
            style="Panel.TFrame",
            padding=(5, 3)
        )

        descripcion_frame.grid(
            row=4,
            column=0,
            columnspan=4,
            sticky="ew",
            padx=4,
            pady=3
        )

        ttk.Label(
            descripcion_frame,
            text="Descripción (máximo 500 caracteres)"
        ).pack(anchor="w", pady=(0, 4))

        self.descripcion_text = tk.Text(
            descripcion_frame,
            height=3,
            wrap="word",
            font=("Segoe UI", 9),
            bg="#fbfcfe",
            fg="#17233b",
            relief="solid",
            bd=1,
            padx=8,
            pady=7
        )

        self.descripcion_text.pack(fill="x")

        botones = ttk.Frame(
            panel,
            style="Panel.TFrame"
        )

        botones.grid(
            row=5,
            column=0,
            columnspan=4,
            sticky="ew",
            pady=(12, 0)
        )

        ttk.Button(
            botones,
            text="＋ Guardar personaje",
            style="Primary.TButton",
            command=self.guardar
        ).pack(side="left", padx=(0, 7))

        self.btn_actualizar = ttk.Button(
            botones,
            text="✎ Actualizar seleccionado",
            style="Success.TButton",
            command=self.actualizar,
            state="disabled"
        )

        self.btn_actualizar.pack(side="left", padx=7)

        self.btn_eliminar = ttk.Button(
            botones,
            text="⌫ Eliminar seleccionado",
            style="Danger.TButton",
            command=self.eliminar,
            state="disabled"
        )

        self.btn_eliminar.pack(side="left", padx=7)

        ttk.Button(
            botones,
            text="Limpiar formulario",
            command=self.limpiar_formulario
        ).pack(side="left", padx=7)

    # ----------------------------------
    # TABLA DE REGISTROS
    # ----------------------------------

    def _construir_tabla(self, parent):

        panel = ttk.Frame(
            parent,
            style="Panel.TFrame",
            padding=15
        )

        panel.grid(
            row=1,
            column=0,
            sticky="nsew"
        )

        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(1, weight=1)

        barra = ttk.Frame(
            panel,
            style="Panel.TFrame"
        )

        barra.grid(
            row=0,
            column=0,
            sticky="ew",
            pady=(0, 10)
        )

        ttk.Label(
            barra,
            text="Lista de respuestas",
            style="Seccion.TLabel"
        ).pack(side="left")

        self.contador = ttk.Label(
            barra,
            text="0 registros",
            style="Ayuda.TLabel"
        )

        self.contador.pack(side="left", padx=12)

        ttk.Label(
            barra,
            text="Buscar:"
        ).pack(side="right", padx=(8, 4))

        busqueda = ttk.Entry(
            barra,
            textvariable=self.vars["busqueda"],
            width=28
        )

        busqueda.pack(side="right")

        self.vars["busqueda"].trace_add(
            "write",
            lambda *_: self.mostrar_registros()
        )

        ttk.Button(
            barra,
            text="↻ Actualizar lista",
            command=lambda: self.cargar_registros(True)
        ).pack(side="right", padx=10)

        tabla_frame = ttk.Frame(
            panel,
            style="Panel.TFrame"
        )

        tabla_frame.grid(
            row=1,
            column=0,
            sticky="nsew"
        )

        tabla_frame.rowconfigure(0, weight=1)
        tabla_frame.columnconfigure(0, weight=1)

        columnas = (
            "id", "nombre", "tipo", "vida", "ataque",
            "defensa", "rareza", "precio", "descripcion",
            "imagen", "fecha_registro"
        )

        self.tabla = ttk.Treeview(
            tabla_frame,
            columns=columnas,
            show="headings",
            selectmode="browse"
        )

        encabezados = {
            "id": ("ID", 60),
            "nombre": ("Nombre", 150),
            "tipo": ("Tipo", 105),
            "vida": ("Vida", 65),
            "ataque": ("Ataque", 70),
            "defensa": ("Defensa", 75),
            "rareza": ("Rareza", 105),
            "precio": ("Precio", 90),
            "descripcion": ("Descripción", 210),
            "imagen": ("Imagen (URL)", 190),
            "fecha_registro": ("Fecha de registro", 135)
        }

        for columna, (titulo, ancho) in encabezados.items():

            self.tabla.heading(
                columna,
                text=titulo
            )

            self.tabla.column(
                columna,
                width=ancho,
                minwidth=55,
                anchor="w" if columna in (
                    "nombre", "descripcion", "imagen"
                ) else "center",
                stretch=False
            )

        scroll_y = ttk.Scrollbar(
            tabla_frame,
            orient="vertical",
            command=self.tabla.yview
        )

        scroll_x = ttk.Scrollbar(
            tabla_frame,
            orient="horizontal",
            command=self.tabla.xview
        )

        self.tabla.configure(
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )

        self.tabla.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        scroll_y.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        scroll_x.grid(
            row=1,
            column=0,
            sticky="ew"
        )

        self.tabla.tag_configure(
            "par",
            background="#ffffff"
        )

        self.tabla.tag_configure(
            "impar",
            background="#f7f8fc"
        )

        self.tabla.bind(
            "<<TreeviewSelect>>",
            self.seleccionar_registro
        )

    # ----------------------------------
    # LEER FORMULARIO
    # ----------------------------------

    def _leer_formulario(self):

        return {
            "nombre": self.vars["nombre"].get(),
            "tipo": self.vars["tipo"].get(),
            "vida": self.vars["vida"].get(),
            "ataque": self.vars["ataque"].get(),
            "defensa": self.vars["defensa"].get(),
            "rareza": self.vars["rareza"].get(),
            "precio": self.vars["precio"].get(),
            "descripcion": self.descripcion_text.get(
                "1.0", "end-1c"
            ),
            "imagen": self.vars["imagen"].get(),
            "fecha_registro": self.vars["fecha_registro"].get()
        }

    # ----------------------------------
    # ERRORES DE BASE DE DATOS
    # ----------------------------------

    def _mostrar_error_db(self, titulo, exc):

        self.estado_db.configure(
            text="● Sin conexión con MySQL",
            foreground="#ffd3d8"
        )

        messagebox.showerror(
            titulo,
            "No fue posible trabajar con pokemon_db.tarjetas.\n\n"
            "Revisa que MySQL esté iniciado en XAMPP y que "
            "exista la tabla tarjetas.\n\n"
            f"Detalle: {exc}",
            parent=self.root
        )

    # ----------------------------------
    # CARGAR REGISTROS
    # ----------------------------------

    def cargar_registros(self, mostrar_error=True):

        try:

            self.registros = obtener_registros()

            self.estado_db.configure(
                text="● Conectado a pokemon_db.tarjetas",
                foreground="#b9f5db"
            )

            self.mostrar_registros()

        except Exception as exc:

            self.registros = []
            self.mostrar_registros()

            self.estado_db.configure(
                text="● Sin conexión con MySQL",
                foreground="#ffd3d8"
            )

            if mostrar_error:
                self._mostrar_error_db(
                    "Error de conexión",
                    exc
                )

    # ----------------------------------
    # MOSTRAR REGISTROS
    # ----------------------------------

    def mostrar_registros(self):

        for item in self.tabla.get_children():
            self.tabla.delete(item)

        texto = self.vars["busqueda"].get().strip().casefold()

        visibles = []

        for registro in self.registros:

            valores_busqueda = " ".join(
                str(registro.get(campo) or "")
                for campo in (
                    "id", "nombre", "tipo", "vida",
                    "ataque", "defensa", "rareza",
                    "precio", "descripcion", "imagen",
                    "fecha_registro"
                )
            ).casefold()

            if not texto or texto in valores_busqueda:
                visibles.append(registro)

        for indice, registro in enumerate(visibles):

            fecha = registro.get("fecha_registro")

            fecha_texto = (
                fecha.strftime("%Y-%m-%d %H:%M")
                if fecha else "—"
            )

            precio = f"{Decimal(str(registro.get('precio') or 0)):.2f}"

            descripcion = str(
                registro.get("descripcion") or ""
            ).replace("\n", " ")

            imagen = str(registro.get("imagen") or "")

            valores = (
                registro.get("id"),
                registro.get("nombre"),
                registro.get("tipo"),
                registro.get("vida"),
                registro.get("ataque"),
                registro.get("defensa"),
                registro.get("rareza"),
                precio,
                descripcion,
                imagen,
                fecha_texto
            )

            self.tabla.insert(
                "",
                "end",
                iid=str(registro["id"]),
                values=valores,
                tags=("par" if indice % 2 == 0 else "impar",)
            )

        self.contador.configure(
            text=f"{len(visibles)} de {len(self.registros)} registros"
        )

    # ----------------------------------
    # GUARDAR PERSONAJE
    # ----------------------------------

    def guardar(self):

        try:

            valores = validar_datos(
                self._leer_formulario()
            )

            nuevo_id = registrar_tarjeta(valores)

            messagebox.showinfo(
                "Registro guardado",
                f"Personaje guardado correctamente.\nID: {nuevo_id}",
                parent=self.root
            )

            self.limpiar_formulario()
            self.cargar_registros()

        except ErrorValidacion as exc:

            messagebox.showwarning(
                "Revisa los datos",
                str(exc),
                parent=self.root
            )

        except Exception as exc:

            self._mostrar_error_db(
                "No se pudo guardar",
                exc
            )

    # ----------------------------------
    # SELECCIONAR PERSONAJE
    # ----------------------------------

    def seleccionar_registro(self, _evento=None):

        seleccion = self.tabla.selection()

        if not seleccion:
            return

        try:
            personaje_id = int(seleccion[0])
        except ValueError:
            return

        registro = next(
            (
                r for r in self.registros
                if int(r["id"]) == personaje_id
            ),
            None
        )

        if not registro:
            return

        self.id_seleccionado = personaje_id

        self.vars["id"].set(
            str(registro.get("id", ""))
        )

        for campo in (
            "nombre", "tipo", "vida", "ataque",
            "defensa", "rareza", "precio", "imagen"
        ):

            valor = registro.get(campo)

            self.vars[campo].set(
                "" if valor is None else str(valor)
            )

        fecha = registro.get("fecha_registro")

        self.vars["fecha_registro"].set(
            fecha.strftime("%Y-%m-%d")
            if fecha else date.today().isoformat()
        )

        self.descripcion_text.delete("1.0", "end")

        self.descripcion_text.insert(
            "1.0",
            registro.get("descripcion") or ""
        )

        self.btn_actualizar.configure(state="normal")
        self.btn_eliminar.configure(state="normal")

    # ----------------------------------
    # ACTUALIZAR PERSONAJE
    # ----------------------------------

    def actualizar(self):

        if self.id_seleccionado is None:

            messagebox.showwarning(
                "Selecciona un personaje",
                "Primero selecciona un registro de la tabla.",
                parent=self.root
            )

            return

        try:

            valores = validar_datos(
                self._leer_formulario()
            )

            actualizado = actualizar_tarjeta(
                self.id_seleccionado,
                valores
            )

            if actualizado:

                messagebox.showinfo(
                    "Registro actualizado",
                    "Los cambios se guardaron correctamente.",
                    parent=self.root
                )

            else:

                messagebox.showwarning(
                    "Sin cambios",
                    "No se encontró el registro seleccionado.",
                    parent=self.root
                )

            self.limpiar_formulario()
            self.cargar_registros()

        except ErrorValidacion as exc:

            messagebox.showwarning(
                "Revisa los datos",
                str(exc),
                parent=self.root
            )

        except Exception as exc:

            self._mostrar_error_db(
                "No se pudo actualizar",
                exc
            )

    # ----------------------------------
    # ELIMINAR PERSONAJE
    # ----------------------------------

    def eliminar(self):

        if self.id_seleccionado is None:

            messagebox.showwarning(
                "Selecciona un personaje",
                "Primero selecciona un registro de la tabla.",
                parent=self.root
            )

            return

        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Seguro que deseas eliminar el personaje "
            f"con ID {self.id_seleccionado}?\n"
            "Esta acción no se puede deshacer.",
            parent=self.root
        )

        if not confirmar:
            return

        try:

            eliminado = eliminar_tarjeta(
                self.id_seleccionado
            )

            if eliminado:

                messagebox.showinfo(
                    "Registro eliminado",
                    "El personaje se eliminó correctamente.",
                    parent=self.root
                )

            else:

                messagebox.showwarning(
                    "No encontrado",
                    "El registro ya no existe.",
                    parent=self.root
                )

            self.limpiar_formulario()
            self.cargar_registros()

        except Exception as exc:

            self._mostrar_error_db(
                "No se pudo eliminar",
                exc
            )

    # ----------------------------------
    # LIMPIAR FORMULARIO
    # ----------------------------------

    def limpiar_formulario(self):

        self.id_seleccionado = None
        self.vars["id"].set("")

        for campo in (
            "nombre", "tipo", "vida", "ataque",
            "defensa", "rareza", "precio", "imagen"
        ):
            self.vars[campo].set("")

        self.vars["fecha_registro"].set(
            date.today().isoformat()
        )

        self.descripcion_text.delete("1.0", "end")

        for seleccionado in self.tabla.selection():
            self.tabla.selection_remove(seleccionado)

        self.btn_actualizar.configure(state="disabled")
        self.btn_eliminar.configure(state="disabled")


def iniciar_formulario():

    root = tk.Tk()

    AplicacionPersonajes(root)

    root.mainloop()