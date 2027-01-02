"""
Módulo: interfaz.py
Autor: Jeancarlo Pérez Pérez
Fecha: 30/12/2026
Ejecución: python main.py
"""

import ctypes
import tkinter as tk
from tkinter import messagebox, ttk

from logica_negocio import (
    ESTADOS_VALIDOS,
    actualizar_estado,
    agregar_juego,
    cargar_juegos,
    eliminar_juego,
)

# ==================================================
# Configuración visual de la aplicación
# ==================================================

COLOR_FONDO = "#0f172a"
COLOR_TARJETA = "#1e293b"
COLOR_FONDO_BARRA_LATERAL = "#4c4949"
COLOR_ACENTO = "#38bdf8"
COLOR_TEXTO = "#f8fafc"
COLOR_TEXTO_SUAVE = "#94a3b8"
SUPERFICIE_SECUNDARIA = "#334155"
COLOR_DIVISOR = "#6b7a8f"

FUENTE = "Segoe UI"

# ==================================================
# Estilos de los elementos gráficos
# ==================================================

ESTILO_LABEL = {
    "bg": COLOR_FONDO, 
    "fg": COLOR_TEXTO, 
    "font": (FUENTE, 12)
}

ESTILO_TITULO = {
    "bg": COLOR_FONDO, 
    "fg": COLOR_TEXTO, 
    "font": (FUENTE, 16, "bold")
}

ESTILO_SUBTITULO = {
    "bg": COLOR_FONDO, 
    "fg": COLOR_TEXTO_SUAVE, 
    "font": (FUENTE, 10)
}

ESTILO_TITULO_APP = {
    "bg": COLOR_TARJETA,
    "fg": COLOR_ACENTO,
    "font": (FUENTE, 16, "bold"),
}

ESTILO_BOTON = {
    "bg": COLOR_TARJETA,
    "fg": COLOR_TEXTO_SUAVE,
    "font": (FUENTE, 11, "bold"),
    "relief": "flat",
    "bd": 0,
    "activebackground": SUPERFICIE_SECUNDARIA,
    "activeforeground": COLOR_TEXTO,
    "anchor": "w",
    "cursor": "hand2",
}

# 56


def configurar_dpi():
    """
    Configura la conciencia DPI de la aplicación en Windows.
    """

    try:
        ctypes.windll.shcore.SetProcessDpiAwareness(1)
    except Exception:  # noqa: BLE001
        ctypes.windll.user32.SetProcessDPIAware()


def activar_barra_oscura(ventana):
    """
    Activa el modo oscuro en la barra de título de la ventana en Windows.
    """
    try:
        ventana.update()
        hwnd = ctypes.windll.user32.GetParent(ventana.winfo_id())
        valor = ctypes.c_int(1)
        ctypes.windll.dwmapi.DwmSetWindowAttribute(
            hwnd,
            20,
            ctypes.byref(valor),
            ctypes.sizeof(valor),
        )
    except Exception:   # noqa: BLE001
        pass


def crear_divisor_horizontal(padre, padx=0, pady=(0, 0), color=COLOR_DIVISOR):
    """
    Crea una línea divisora horizontal de 1px dentro del contenedor 
    donde sea instanciado.
    """
    
    divisor_h = tk.Frame(padre, bg=color, height=1)
    divisor_h.pack(fill="x", padx=padx, pady=pady)


def crear_ventana():
    """
    Configura y crea la ventana principal (raíz).
    """

    configurar_dpi()

    # Configura la ventana raíz
    ventana = tk.Tk()
    ventana.title("Catálogo de Videojuegos")
    ventana.state("zoomed")
    ventana.minsize(900, 560)
    ventana.config(bg=COLOR_FONDO)
    activar_barra_oscura(ventana)

    # ======================================================================
    # Sección A: Barra lateral izquierda, Label, Button...
    # ======================================================================

    # Tarjeta contenedora: barra_lateral (Frame)
    barra_lateral = tk.Frame(ventana, bg=COLOR_TARJETA, width=250)
    barra_lateral.pack(side="left", fill="y")
    barra_lateral.pack_propagate(False)

    # Divisor vertical
    tk.Frame(ventana, bg=COLOR_DIVISOR, width=1).pack(side="left", fill="y")

    titulo_app = tk.Label(barra_lateral, text="CATÁLOGO", **ESTILO_TITULO_APP)
    titulo_app.pack(padx=20, pady=(25, 10))

    # Divisor horizontal
    crear_divisor_horizontal(barra_lateral, padx=15, pady=(30, 23))

    # Contenedores de botones de navegación
    contenedor_btn_inicio = tk.Frame(barra_lateral, bg=COLOR_TARJETA)
    contenedor_btn_inicio.pack(fill="x", padx=12, pady=(3, 5))

    btn_inicio = tk.Button(
        contenedor_btn_inicio, text="Inicio", **ESTILO_BOTON, padx=12
    )
    btn_inicio.config(bg=SUPERFICIE_SECUNDARIA, fg=COLOR_TEXTO)
    btn_inicio.pack(fill="x", padx=0, pady=0, ipady=2)

    contenedor_btn_agregar = tk.Frame(barra_lateral, bg=COLOR_TARJETA)
    contenedor_btn_agregar.pack(fill="x", padx=12, pady=5)

    btn_agregar = tk.Button(
        contenedor_btn_agregar, text="Agregar videojuego", **ESTILO_BOTON, padx=12
    )
    btn_agregar.pack(fill="x", padx=0, pady=0, ipady=2)

    contenedor_btn_biblioteca = tk.Frame(barra_lateral, bg=COLOR_TARJETA)
    contenedor_btn_biblioteca.pack(fill="x", padx=12, pady=5)

    btn_biblioteca = tk.Button(
        contenedor_btn_biblioteca, text="Biblioteca", **ESTILO_BOTON, padx=12
    )
    btn_biblioteca.pack(fill="x", padx=0, pady=0, ipady=2)

    # ======================================================================
    # Sección B: Área principal de contenido
    # ======================================================================

    # Contenedor principal
    area_contenido = tk.Frame(ventana, bg=COLOR_FONDO)
    area_contenido.pack(side="right", fill="both", expand=True)


    # ===========================================================================
    # BLOQUE: VISTA INICIO
    # ===========================================================================

    # Contenedor de vista Inicio
    vista_inicio = tk.Frame(area_contenido, bg=COLOR_FONDO)
    vista_inicio.pack(fill="both", expand=True)

    # Contenedor de encabezado inicio
    contenedor_encabezado_inicio = tk.Frame(vista_inicio, bg=COLOR_FONDO)
    contenedor_encabezado_inicio.pack(padx=25, pady=(25, 0), anchor="w")

    tk.Label(
        contenedor_encabezado_inicio, 
        text="Bienvenido a tu Catálogo", 
        pady=0,
        **ESTILO_TITULO
    ).pack(anchor="w", pady=0)
    tk.Label(
        contenedor_encabezado_inicio,
        text="Administra y consulta el estado de tu colección de videojuegos.",
        pady=0,
        **ESTILO_SUBTITULO,
    ).pack(anchor="w", pady=0)

    # Divisor horizontal 
    crear_divisor_horizontal(vista_inicio, padx=25, pady=(12, 5))

    # Contenedor general de las tarjetas
    contenedor_tarjetas = tk.Frame(vista_inicio, bg=COLOR_FONDO)
    contenedor_tarjetas.pack(fill="x", padx=25, pady=(20, 0))

    # ---------------------------------------------------------------------------
    # TARJETA 'TOTAL' Y CONTENIDO...
    # ---------------------------------------------------------------------------

    tarjeta_total = tk.Frame(contenedor_tarjetas, bg=COLOR_TARJETA)
    tarjeta_total.pack(side="left", fill="both", expand=True, padx=(0, 12))

    tk.Label(
        tarjeta_total,
        text="Total de juegos",
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO_SUAVE,
        font=(FUENTE, 10),
    ).pack(anchor="w", padx=25, pady=(10, 3))

    lbl_total = tk.Label(
        tarjeta_total,
        text="0",
        bg=COLOR_TARJETA,
        fg=COLOR_ACENTO,
        font=(FUENTE, 24, "bold"),
    )
    lbl_total.pack(anchor="w", padx=25, pady=(3, 10))

    # ---------------------------------------------------------------------------
    # TARJETA 'PENDIENTES' Y CONTENIDO...
    # ---------------------------------------------------------------------------

    tarjeta_pendientes = tk.Frame(contenedor_tarjetas, bg=COLOR_TARJETA)
    tarjeta_pendientes.pack(side="left", fill="both", expand=True, padx=(0, 12))

    tk.Label(
        tarjeta_pendientes,
        text="Pendientes",
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO_SUAVE,
        font=(FUENTE, 10),
    ).pack(anchor="w", padx=25, pady=(10, 3))

    lbl_pendientes = tk.Label(
        tarjeta_pendientes,
        text="0",
        bg=COLOR_TARJETA,
        fg=COLOR_ACENTO,
        font=(FUENTE, 24, "bold"),
    )
    lbl_pendientes.pack(anchor="w", padx=25, pady=(3, 10))

    # ---------------------------------------------------------------------------
    # TARJETA 'JUGANDO' Y CONTENIDO...
    # ---------------------------------------------------------------------------

    tarjeta_jugando = tk.Frame(contenedor_tarjetas, bg=COLOR_TARJETA)
    tarjeta_jugando.pack(side="left", fill="both", expand=True, padx=(0, 12))

    tk.Label(
        tarjeta_jugando,
        text="Jugando",
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO_SUAVE,
        font=(FUENTE, 10),
    ).pack(anchor="w", padx=25, pady=(10, 3))

    lbl_jugando = tk.Label(
        tarjeta_jugando,
        text="0",
        bg=COLOR_TARJETA,
        fg=COLOR_ACENTO,
        font=(FUENTE, 24, "bold"),
    )
    lbl_jugando.pack(anchor="w", padx=25, pady=(3, 10))

    # ---------------------------------------------------------------------------
    # TARJETA 'COMPLETADOS' Y CONTENIDO...
    # ---------------------------------------------------------------------------
    tarjeta_completados = tk.Frame(contenedor_tarjetas, bg=COLOR_TARJETA)
    tarjeta_completados.pack(side="left", fill="both", expand=True, padx=0)

    tk.Label(
        tarjeta_completados,
        text="Completados",
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO_SUAVE,
        font=(FUENTE, 10),
    ).pack(anchor="w", padx=25, pady=(10, 3))

    lbl_completados = tk.Label(
        tarjeta_completados,
        text="0",
        bg=COLOR_TARJETA,
        fg=COLOR_ACENTO,
        font=(FUENTE, 24, "bold"),
    )
    lbl_completados.pack(anchor="w", padx=25, pady=(3, 10))

    # ---------------------------------------------------------------------------
    # CONTENEDOR INFERIOR: Panel Recientes y Contenedor Acciones Rápidas
    # ---------------------------------------------------------------------------

    # Divisor de tarjetas y contenedor inferior
    crear_divisor_horizontal(vista_inicio, padx=25, pady=(25, 0))

    contenedor_inferior = tk.Frame(vista_inicio, bg=COLOR_FONDO)
    contenedor_inferior.pack(fill="both", expand=True, padx=25, pady=20)
    contenedor_inferior.columnconfigure(0, weight=2)
    contenedor_inferior.columnconfigure(1, weight=1)
    contenedor_inferior.rowconfigure(0, weight=1)

    # ========================================
    # Panel Recientes y contenido.... 
    # ========================================

    panel_recientes = tk.Frame(contenedor_inferior, bg=COLOR_TARJETA)
    panel_recientes.grid(row=0, column=0, sticky="nsew", padx=(0, 10))

    tk.Label(
        panel_recientes,
        text="Juegos recientes",
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 13, "bold"),
    ).pack(anchor="w", padx=25, pady=(10, 5))

    # Divisor
    crear_divisor_horizontal(panel_recientes, padx=25, pady=(0, 15))

    # Contenedor lista_recientes()
    lista_recientes = tk.Frame(panel_recientes, bg=COLOR_TARJETA)
    lista_recientes.pack(fill="both", expand=True, padx=25, pady=(0, 18))

    # Tabla: Juegos recientes
    tabla_recientes = ttk.Treeview(
        lista_recientes,
        columns=("nombre", "anio", "estado"),
        show="headings",
        height=5,
    )
    tabla_recientes.heading("nombre", text="Nombre", anchor="w")
    tabla_recientes.heading("anio", text="Año", anchor="w")
    tabla_recientes.heading("estado", text="Estado", anchor="w")
    tabla_recientes.column("nombre", anchor="w")
    tabla_recientes.column("anio", anchor="w")
    tabla_recientes.column("estado", anchor="w")
    tabla_recientes.pack(fill="both", expand=True)

    # Configura el estilo 'cebra' entre filas
    tabla_recientes.tag_configure("par", background=COLOR_TARJETA)
    tabla_recientes.tag_configure("impar", background="#28364d")


    # ========================================
    # Panel Acciones y contenido.... 
    # ========================================
    panel_acciones = tk.Frame(contenedor_inferior, bg=COLOR_TARJETA)
    panel_acciones.grid(row=0, column=1, sticky="nsew")

    tk.Label(
        panel_acciones,
        text="Acciones rápidas",
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 13, "bold"),
    ).pack(anchor="w", padx=25, pady=(10, 5))

    # Divisor
    crear_divisor_horizontal(panel_acciones, padx=25, pady=(0, 15))

    btn_rapido_agregar = tk.Button(
        panel_acciones,
        text="+ Agregar videojuego",
        bg=SUPERFICIE_SECUNDARIA,
        fg=COLOR_TEXTO,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=(FUENTE, 11, "bold"),
        activebackground=COLOR_ACENTO,
        command=lambda: mostrar_vista("agregar"),
    )
    btn_rapido_agregar.pack(fill="x", padx=25, pady=(0, 10), ipady=4)

    btn_rapido_biblioteca = tk.Button(
        panel_acciones,
        text="Ver biblioteca",
        bg=SUPERFICIE_SECUNDARIA,
        fg=COLOR_TEXTO,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=(FUENTE, 11, "bold"),
        activebackground=COLOR_ACENTO,
        command=lambda: mostrar_vista("biblioteca"),
    )
    btn_rapido_biblioteca.pack(fill="x", padx=25, pady=(0, 10), ipady=4)


    # ===========================================================================
    # BLOQUE: VISTA AGREGAR
    # ===========================================================================

    # Contenedor de vista Agregar
    vista_agregar = tk.Frame(area_contenido, bg=COLOR_FONDO)

    # Contenedor encabezado agregar
    contenedor_encabezado_agregar = tk.Frame(vista_agregar, bg=COLOR_FONDO)
    contenedor_encabezado_agregar.pack(padx=25, pady=(25, 0), anchor="w")

    tk.Label(
        contenedor_encabezado_agregar, 
        text="Agregar videojuego", 
        pady=0,
        **ESTILO_TITULO
    ).pack(anchor="w", pady=0)
    tk.Label(
        contenedor_encabezado_agregar,
        text="Registra un nuevo título en tu colección.",
        pady=0,
        **ESTILO_SUBTITULO,
    ).pack(anchor="w", pady=0)

    # Divisor horizontal
    crear_divisor_horizontal(vista_agregar, padx=25, pady=(12, 5))

    # Contenedor tarjetas Agregar
    contenedor_agregar = tk.Frame(vista_agregar, bg=COLOR_FONDO)
    contenedor_agregar.pack(fill="both", expand=True, padx=25, pady=20)
    contenedor_agregar.columnconfigure(0, weight=3)
    contenedor_agregar.columnconfigure(1, weight=2)
    contenedor_agregar.rowconfigure(0, weight=1)

    # ---------------------------------------------------------------------------
    # FORMULARIO DE VISTA AGREGAR
    # ---------------------------------------------------------------------------

    # Contenedor formulario de Vista Agregar
    contenedor_formulario = tk.Frame(contenedor_agregar, bg=COLOR_TARJETA)
    contenedor_formulario.grid(row=0, column=0, sticky="new", padx=(0, 10))

    tk.Label(
        contenedor_formulario, 
        text="Formulario de videojuego", 
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 13, "bold"),
    ).pack(anchor="w", padx=25, pady=(10, 5))

    # Divisor
    crear_divisor_horizontal(contenedor_formulario, padx=25, pady=(0, 15))

    # Label para nombre y Entry para nombre
    tk.Label(
        contenedor_formulario, 
        text="Nombre del videojuego", 
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 10, "bold"),
    ).pack(anchor="w", padx=25, pady=(0, 5))

    entry_nombre = tk.Entry(
        contenedor_formulario, 
        bg=SUPERFICIE_SECUNDARIA,
        fg=COLOR_TEXTO,
        insertbackground=COLOR_TEXTO,
        relief="flat",
        bd=0,
        highlightthickness=6,
        highlightbackground=SUPERFICIE_SECUNDARIA,
        highlightcolor=SUPERFICIE_SECUNDARIA,
        font=(FUENTE, 10)
    )
    entry_nombre.pack(fill="x", padx=25, pady=(0, 25))

    # Label para Año de lanzamiento y Entry para Año de lanzamiento
    tk.Label(
        contenedor_formulario, 
        text="Año de lanzamiento", 
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 10, "bold"),
    ).pack(anchor="w", padx=25, pady=(0, 5))

    entry_anio = tk.Entry(
        contenedor_formulario, 
        bg=SUPERFICIE_SECUNDARIA,
        fg=COLOR_TEXTO,
        insertbackground=COLOR_TEXTO,
        relief="flat",
        bd=0,
        highlightthickness=6,
        highlightbackground=SUPERFICIE_SECUNDARIA,
        highlightcolor=SUPERFICIE_SECUNDARIA,
        font=(FUENTE, 10),
    )
    entry_anio.pack(fill="x", padx=25, pady=(0, 25))

    # Divisor
    crear_divisor_horizontal(contenedor_formulario, padx=25, pady=(0, 15))

    # BooleanVar y StringVar para Multijugador y Estado Inicial
    var_multijugador = tk.BooleanVar(value=False)
    chk_multijugador = tk.Checkbutton(
        contenedor_formulario,
        text="¿Tiene multijugador?",
        variable=var_multijugador,
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        activebackground=COLOR_TARJETA,
        activeforeground=COLOR_TEXTO,
        selectcolor=SUPERFICIE_SECUNDARIA,
        font=(FUENTE, 10, "bold")
    )
    chk_multijugador.pack(anchor="w", padx=25, pady=(0, 15))

    # Divisor
    crear_divisor_horizontal(contenedor_formulario, padx=25, pady=(0, 15))

    # Label para Estado Inicial
    tk.Label(
        contenedor_formulario, 
        text="Estado inicial", 
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 10, "bold"),
    ).pack(anchor="w", padx=25, pady=(0, 0))

    # StringVar y OptionMenu para Pendiente
    var_estado = tk.StringVar(value="Pendiente")
    menu_estado = tk.OptionMenu(
        contenedor_formulario,
        var_estado,
        *ESTADOS_VALIDOS
    )
    menu_estado.config(
        bg=SUPERFICIE_SECUNDARIA,
        fg=COLOR_TEXTO,
        activebackground=COLOR_ACENTO,
        relief="flat",
        bd=0,
        highlightthickness=0,
        font=(FUENTE, 10)
    )
    menu_estado["menu"].config(
        bg=SUPERFICIE_SECUNDARIA, 
        fg=COLOR_TEXTO, 
        activebackground=COLOR_ACENTO, 
        bd=0
    )
    menu_estado.pack(anchor="w", padx=25, pady=(0, 25))

    # Divisor
    crear_divisor_horizontal(contenedor_formulario, padx=25, pady=(0, 15))

    # ========================================
    # BOTÓN y FUNCIÓN 'GUARDAR VIDEOJUEGO'
    # ========================================

    btn_guardar = tk.Button(
        contenedor_formulario, 
        text="Guardar videojuego",
        bg=COLOR_ACENTO,
        fg=COLOR_FONDO,
        font=(FUENTE, 11, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2"
    )
    btn_guardar.pack(anchor="w", padx=25, pady=(15, 10), ipadx=20, ipady=6)

    lbl_mensaje_agregar = tk.Label(
        contenedor_formulario,
        text="",
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 10)
    )
    lbl_mensaje_agregar.pack(anchor="w", padx=25, pady=(0, 10))

    # Panel información y contenido
    panel_info_agregar = tk.Frame(
        contenedor_agregar,
        bg=COLOR_TARJETA
    )
    panel_info_agregar.grid(row=0, column=1, sticky="new")

    tk.Label(
        panel_info_agregar, 
        text="Guía rápida", 
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 13, "bold"),
    ).pack(anchor="w", padx=25, pady=(10, 5))

    # Divisor
    crear_divisor_horizontal(panel_info_agregar, padx=25, pady=(0, 15))

    tk.Label(
        panel_info_agregar, 
        text=(
            "• El nombre del juego no puede estar vacío (obligatorio).\n\n"
            "• El año de lanzamiento debe ser un número entero entre 1970 y 2030.\n\n"
            "• Selecciona si el videojuego tiene modo multijugador (opcional).\n\n"
            "• Estado opcional. Si no se selecciona, será por defecto 'Pendiente'."
        ), 
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 10),
        justify="left",
        wraplength=420,
    ).pack(anchor="w", padx=25, pady=(5, 20))

    # Divisor
    crear_divisor_horizontal(panel_info_agregar, padx=25, pady=(0, 15))

    tk.Label(
        panel_info_agregar, 
        text="Último juego registrado", 
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO_SUAVE,
        font=(FUENTE, 12, "bold"),
    ).pack(anchor="w", padx=25, pady=(24, 4))

    lbl_ultimo_agregado = tk.Label(
        panel_info_agregar, 
        text="Sin registros aún.", 
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO_SUAVE,
        font=(FUENTE, 10, "bold"),
    )
    lbl_ultimo_agregado.pack(anchor="w", padx=25, pady=(0, 20))


    # ===========================================================================
    # BLOQUE: VISTA BIBLIOTECA
    # ===========================================================================

    # Contenedor de vista Biblioteca
    vista_biblioteca = tk.Frame(area_contenido, bg=COLOR_FONDO)

    # Contenedor encabezado biblioteca
    contenedor_encabezado_biblio = tk.Frame(vista_biblioteca, bg=COLOR_FONDO)
    contenedor_encabezado_biblio.pack(padx=25, pady=(25, 0), anchor="w")
    
    tk.Label(
        contenedor_encabezado_biblio, 
        text="Tu biblioteca",
        pady=0,
        **ESTILO_TITULO
    ).pack(anchor="w", pady=0)
    tk.Label(
        contenedor_encabezado_biblio, 
        text="Consulta y administra todos tus videojuegos registrados.", 
        pady=0,
        **ESTILO_SUBTITULO,
    ).pack(anchor="w", pady=0)

    # Divisor
    crear_divisor_horizontal(vista_biblioteca, padx=25, pady=(12, 5))

    # ---------------------------------------------------------------------------
    # CONTENEDOR DE TABLA, CREAR Y CONFIGURAR TABLA. BARRA ACCIONES RÁPIDAS
    # Configura los estilos de Treeview y Scrollbar
    # ---------------------------------------------------------------------------

    # Contenedor de la tabla tkk
    contenedor_tabla = tk.Frame(
        vista_biblioteca,
        bg=COLOR_TARJETA
    )
    contenedor_tabla.pack(fill="both", expand=True, padx=25, pady=(0, 10))

    # Configura el estilo y tema 'clam' para la tabla
    estilo = ttk.Style()
    estilo.theme_use("clam")
    estilo.layout(
        "Treeview",
        [("Treeview.treearea", {"sticky": "nsew"})]
    )
    estilo.configure(
        "Treeview",
        background=COLOR_TARJETA,
        foreground=COLOR_TEXTO,
        fieldbackground=COLOR_TARJETA,
        borderwidth=0,
        rowheight=44,
        font=(FUENTE, 10)
    )
    estilo.configure(
        "Treeview.Heading",
        background=COLOR_FONDO,
        foreground=COLOR_ACENTO,
        relief="flat",
        padding=(10, 8),
        borderwidth=0,
        font=(FUENTE, 10, "bold"),
    )
    estilo.map(
        "Treeview.Heading",
        background=[("active", SUPERFICIE_SECUNDARIA)]
    )
    estilo.map(
        "Treeview",
        background=[("selected", COLOR_ACENTO)],
        foreground=[("selected", COLOR_FONDO)],
    )
    estilo.configure(
        "Vertical.TScrollbar",
        background=SUPERFICIE_SECUNDARIA,
        troughcolor=COLOR_TARJETA,
        bordercolor=COLOR_TARJETA,
        arrowcolor=COLOR_TEXTO_SUAVE,
        relief="flat",
        width=10,
    )
    estilo.map(
        "Vertical.TScrollbar",
        background=[("active", COLOR_ACENTO)],
    )

    # Crea la barra navegación (Scrollbar) para Treeview tabla_juegos
    scrollbar_tabla = ttk.Scrollbar(
        contenedor_tabla,
        style="Vertical.TScrollbar",
        orient="vertical",
    )
    
    # Crea y configura el TreeView llamada tabla_juegos y Scrollbar
    tabla_juegos = ttk.Treeview(
        contenedor_tabla,
        yscrollcommand=scrollbar_tabla.set,
        columns=("nombre", "anio", "multijugador", "estado"),
        show="headings"
    )
    scrollbar_tabla.config(command=tabla_juegos.yview)
    tabla_juegos.heading("nombre", text="Nombre", anchor="w")
    tabla_juegos.heading("anio", text="Año", anchor="w")
    tabla_juegos.heading("multijugador", text="Multijugador", anchor="w")
    tabla_juegos.heading("estado", text="Estado", anchor="w")
    tabla_juegos.column("nombre", width=300, anchor="w")
    tabla_juegos.column("anio", width=100, anchor="w")
    tabla_juegos.column("multijugador", width=150, anchor="w")
    tabla_juegos.column("estado", width=150, anchor="w")
    scrollbar_tabla.pack(side="right", fill="y", pady=15, padx=(0, 8))
    tabla_juegos.pack(side="left", fill="both", expand=True, padx=(15, 10), pady=15)

    # Configura el estilo 'cebra' entre filas
    tabla_juegos.tag_configure("par", background=COLOR_TARJETA)
    tabla_juegos.tag_configure("impar", background="#28364d")

    # Divisor
    crear_divisor_horizontal(vista_biblioteca, padx=25, pady=(0, 10))

    # Contendor de Acciones Rápidas biblioteca
    barra_acciones_biblio = tk.Frame(vista_biblioteca, bg=COLOR_TARJETA)
    barra_acciones_biblio.pack(fill="x", padx=25, pady=(0, 20))

    # Contenido de Acciones Rápidas biblioteca
    tk.Label(
        barra_acciones_biblio,
        text="Nuevo estado:",
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 10, "bold")
    ).pack(side="left", padx=(10, 10), pady=15)

    var_nuevo_estado = tk.StringVar(value="Jugando")
    menu_nuevo_estado = tk.OptionMenu(
        barra_acciones_biblio,
        var_nuevo_estado,
        *ESTADOS_VALIDOS
    )
    menu_nuevo_estado.config(
        bg=SUPERFICIE_SECUNDARIA,
        fg=COLOR_TEXTO,
        activebackground=COLOR_ACENTO,
        relief="flat",
        bd=0,
        highlightthickness=0,
        font=(FUENTE, 10, "bold")
    )
    menu_nuevo_estado["menu"].config(
        bg=SUPERFICIE_SECUNDARIA,
        fg=COLOR_TEXTO,
        activebackground=COLOR_ACENTO,
        bd=0
    )
    menu_nuevo_estado.pack(side="left", padx=(0, 12), pady=12, ipadx=12, ipady=4)

    btn_cambiar_estado = tk.Button(
        barra_acciones_biblio,
        text="Actualizar estado",
        bg=COLOR_ACENTO,
        fg=COLOR_FONDO,
        font=(FUENTE, 10, "bold"),
        relief="flat",
        highlightthickness=0,
        bd=0,
        cursor="hand2"
    )
    btn_cambiar_estado.pack(side="left", padx=(0, 12), pady=12, ipadx=12, ipady=4)

    lbl_mensaje_biblio = tk.Label(
        barra_acciones_biblio,
        text="",
        bg=COLOR_TARJETA,
        fg=COLOR_TEXTO,
        font=(FUENTE, 10)
    )
    lbl_mensaje_biblio.pack(side="left", padx=10)

    btn_eliminar = tk.Button(
        barra_acciones_biblio,
        text="Eliminar seleccionado",
        bg="#ef4444",
        fg=COLOR_TEXTO,
        font=(FUENTE, 10, "bold"),
        relief="flat",
        bd=0,
        cursor="hand2"
    )
    btn_eliminar.pack(side="right", padx=20, pady=12, ipadx=12, ipady=4)


    # ======================================================================
    # Diccionario 'vistas' y funciones mostrar_vista(), guardar_videojuego()
    # ======================================================================

    vistas = {
        "inicio": vista_inicio,
        "agregar": vista_agregar,
        "biblioteca": vista_biblioteca,
    }

    botones = {
        "inicio": btn_inicio,
        "agregar": btn_agregar,
        "biblioteca": btn_biblioteca,
    }

    def mostrar_vista(nombre_vista):
        for vista in vistas.values():
            vista.pack_forget()

        vistas[nombre_vista].pack(fill="both", expand=True)

        if nombre_vista == "biblioteca":
            lbl_mensaje_biblio.config(text="")
            actualizar_tabla()

        for clave, boton in botones.items():
            if clave == nombre_vista:
                boton.config(bg=SUPERFICIE_SECUNDARIA, fg=COLOR_TEXTO)
            else:
                boton.config(bg=COLOR_TARJETA, fg=COLOR_TEXTO_SUAVE)

    def actualizar_estadisticas():
        juegos = cargar_juegos()
        total = len(juegos)

        pendientes = 0
        jugando = 0
        completados = 0

        for juego in juegos:
            if juego["estado"] == "Pendiente":
                pendientes += 1
            elif juego["estado"] == "Jugando":
                jugando += 1
            elif juego["estado"] == "Completado":
                completados += 1

        lbl_total.config(text=str(total))
        lbl_pendientes.config(text=str(pendientes))
        lbl_jugando.config(text=str(jugando))
        lbl_completados.config(text=str(completados))


    def actualizar_recientes():
        for fila in tabla_recientes.get_children():
            tabla_recientes.delete(fila)

        juegos = cargar_juegos()

        if not juegos:
            tabla_recientes.insert(
                "",
                tk.END,
                values=("Aún no hay videojuegos registrados.", "", ""),
            )
        else:
            for indice, juego in enumerate(reversed(juegos[-11:])):
                etiqueta = "par" if indice % 2 == 0 else "impar"

                tabla_recientes.insert(
                    "",
                    tk.END,
                    tags=(etiqueta,),
                    values=(
                        juego["nombre"],
                        juego["anio"],
                        juego["estado"],
                    )
                )


    def actualizar_ultimo_agregado():
        juegos = cargar_juegos()
        if not juegos:
            lbl_ultimo_agregado.config(
                text="Sin registros aún.",
                fg=COLOR_TEXTO_SUAVE,
            )
        else:
            ultimo = juegos[-1]
            lbl_ultimo_agregado.config(
                text=f"{ultimo['nombre']} {ultimo['anio']} • {ultimo['estado']}",
                fg=COLOR_ACENTO,
            )


    def actualizar_tabla():
        for fila in tabla_juegos.get_children():
            tabla_juegos.delete(fila)

        juegos = cargar_juegos()

        if not juegos:
            tabla_juegos.insert(
                "",
                tk.END,
                values=("Aún no hay videojuegos registrados.", "", "", ""),
            )
        else:
            for indice, juego in enumerate(juegos):
                etiqueta = "par" if indice % 2 == 0 else "impar"

                tabla_juegos.insert(
                    "", 
                    tk.END, 
                    iid=str(juego["id"]),
                    tags=(etiqueta,),
                    values=(
                        juego["nombre"], 
                        juego["anio"], 
                        "Sí" if juego["multijugador"] else "No", 
                        juego["estado"]
                    ),
                )


    def guardar_videojuego():
        nombre = entry_nombre.get().strip()
        anio_texto = entry_anio.get().strip()
        multijugador = var_multijugador.get()
        estado = var_estado.get()

        if not nombre:
            lbl_mensaje_agregar.config(
                text="El nombre del videojuego es obligatorio.", fg="#f87171"
            )
            return

        try:
            anio = int(anio_texto)
        except ValueError:
            lbl_mensaje_agregar.config(
                text="El año debe ser un número entero válido.", fg="#f87171"
            )
            return

        juegos_actuales = cargar_juegos()
        for juego in juegos_actuales:
            if juego["nombre"].strip().lower() == nombre.lower():
                lbl_mensaje_agregar.config(
                    text=f'El videojuego "{nombre}" ya está registrado.',
                    fg="#f87171",
                )
                return

        if agregar_juego(nombre, anio, multijugador, estado):
            lbl_mensaje_agregar.config(text="¡Guardado con éxito!", fg="#4ade80")
            entry_nombre.delete(0, tk.END)
            entry_anio.delete(0, tk.END)
            var_multijugador.set(False)
            var_estado.set("Pendiente")
            actualizar_estadisticas()   
            actualizar_recientes()
            actualizar_tabla()
            actualizar_ultimo_agregado()
        else:
            lbl_mensaje_agregar.config(
                text="¡Año inválido!. Ingresa un año dentro del rango (1970 - 2030)", 
                fg="#f87171"
            )


    def cambiar_estado_seleccionado():
        seleccion = tabla_juegos.selection()
        if not seleccion:
            lbl_mensaje_biblio.config(
                text="Primero selecciona un videojuego de la tabla.",
                fg="#f87171",
            )
            return

        id_juego = int(seleccion[0])
        nuevo_estado = var_nuevo_estado.get()

        if actualizar_estado(id_juego, nuevo_estado):
            lbl_mensaje_biblio.config(
                text=f'Estado actualizado a "{nuevo_estado}".',
                fg="#4ade80",
            )
            actualizar_tabla()
            actualizar_estadisticas()
            actualizar_recientes()
            actualizar_ultimo_agregado()
        else:
            lbl_mensaje_biblio.config(
                text="No se pudo actualizar el estado.",
                fg="#f87171",
            )


    def eliminar_seleccionado():
        seleccion = tabla_juegos.selection()
        if not seleccion:
            lbl_mensaje_biblio.config(
                text="Primero selecciona un videojuego de la tabla.",
                fg="#f87171",
            )
            return

        id_juego = int(seleccion[0])
        nombre_juego = tabla_juegos.item(seleccion[0], "values")[0]

        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            f'¿Seguro que deseas eliminar "{nombre_juego}"?',
            parent=ventana,
        )
        if not confirmar:
            return

        if eliminar_juego(id_juego):
            lbl_mensaje_biblio.config(
                text="Videojuego eliminado.",
                fg="#4ade80",
            )
            actualizar_tabla()
            actualizar_estadisticas()
            actualizar_recientes()
            actualizar_ultimo_agregado()
        else:
            lbl_mensaje_biblio.config(
                text="No se pudo eliminar el juego.",
                fg="#f87171",
            )


    

    btn_inicio.config(command=lambda: mostrar_vista("inicio"))
    btn_agregar.config(command=lambda: mostrar_vista("agregar"))
    btn_biblioteca.config(command=lambda: mostrar_vista("biblioteca"))
    btn_guardar.config(command=guardar_videojuego)
    btn_cambiar_estado.config(command=cambiar_estado_seleccionado)
    btn_eliminar.config(command=eliminar_seleccionado)

    actualizar_estadisticas()
    actualizar_recientes()
    actualizar_tabla()
    actualizar_ultimo_agregado()

    ventana.mainloop()


crear_ventana()
