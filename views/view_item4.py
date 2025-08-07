import flet as ft
import sqlite3
from datetime import datetime

# Configuración de la base de datos
DB_NAME = "efemerides.db"

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS efemerides (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            dia INTEGER NOT NULL,
            mes INTEGER NOT NULL,
            año INTEGER NOT NULL,
            descripcion TEXT NOT NULL,
            fecha_creacion TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    conn.close()

def add_efemeride(dia, mes, año, descripcion):
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO efemerides (dia, mes, año, descripcion)
        VALUES (?, ?, ?, ?)
    ''', (dia, mes, año, descripcion))
    conn.commit()
    conn.close()

def get_efemerides(limit=10, offset=0):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        SELECT * FROM efemerides
        ORDER BY mes, dia, año
        LIMIT ? OFFSET ?
    ''', (limit, offset))
    resultados = cursor.fetchall()
    conn.close()
    return resultados

def count_efemerides():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM efemerides')
    total = cursor.fetchone()[0]
    conn.close()
    return total

def build_view_item4(page: ft.Page):
    # Inicializar la base de datos
    init_db()
    
    # Variables de estado
    current_page = 1
    efemerides_per_page = 10
    
    # Componentes UI
    dia_field = ft.TextField(label="Día", width=100)
    mes_dropdown = ft.Dropdown(
        label="Mes",
        width=100,
        options=[
            ft.dropdown.Option("1", "Enero"),
            ft.dropdown.Option("2", "Febrero"),
            ft.dropdown.Option("3", "Marzo"),
            ft.dropdown.Option("4", "Abril"),
            ft.dropdown.Option("5", "Mayo"),
            ft.dropdown.Option("6", "Junio"),
            ft.dropdown.Option("7", "Julio"),
            ft.dropdown.Option("8", "Agosto"),
            ft.dropdown.Option("9", "Septiembre"),
            ft.dropdown.Option("10", "Octubre"),
            ft.dropdown.Option("11", "Noviembre"),
            ft.dropdown.Option("12", "Diciembre"),
        ]
    )
    año_field = ft.TextField(label="Año", width=100)
    descripcion_field = ft.TextField(label="Descripción", multiline=True, min_lines=2)
    efemerides_list = ft.ListView(expand=True)
    page_info = ft.Text()
    pagination_controls = ft.Row()
    message_display = ft.Text("", color=ft.Colors.RED, visible=False)

    def show_message(text, is_error=True):
        message_display.value = text
        message_display.color = ft.Colors.RED if is_error else ft.Colors.GREEN
        message_display.visible = True
        page.update()
        # Ocultar el mensaje después de 3 segundos
        def hide_message():
            message_display.visible = False
            page.update()
        import threading
        timer = threading.Timer(3.0, hide_message)
        timer.start()

    def load_data():
        offset = (current_page - 1) * efemerides_per_page
        efemerides = get_efemerides(efemerides_per_page, offset)
        
        efemerides_list.controls.clear()
        for efem in efemerides:
            efemerides_list.controls.append(
                ft.ListTile(
                    title=ft.Text(f"{efem['dia']}/{efem['mes']}/{efem['año']}"),
                    subtitle=ft.Text(efem['descripcion']),
                    leading=ft.Icon(ft.Icons.EVENT),
                )
            )
        
        total = count_efemerides()
        page_info.value = f"Página {current_page} - Mostrando {len(efemerides)} de {total} efemérides"
        update_pagination_controls(total)
        page.update()

    def update_pagination_controls(total):
        total_pages = max(1, (total + efemerides_per_page - 1) // efemerides_per_page)
        pagination_controls.controls.clear()
        
        # Botón Anterior
        prev_btn = ft.IconButton(
            icon=ft.Icons.ARROW_BACK,
            on_click=lambda e: change_page(-1),
            disabled=current_page <= 1
        )
        
        # Botones de página
        start_page = max(1, current_page - 2)
        end_page = min(total_pages, current_page + 2)
        
        for p in range(start_page, end_page + 1):
            pagination_controls.controls.append(
                ft.TextButton(
                    text=str(p),
                    on_click=lambda e, p=p: go_to_page(p),
                    style=ft.ButtonStyle(
                        color=ft.Colors.BLUE if p == current_page else None
                    )
                )
            )
        
        # Botón Siguiente
        next_btn = ft.IconButton(
            icon=ft.Icons.ARROW_FORWARD,
            on_click=lambda e: change_page(1),
            disabled=current_page >= total_pages
        )
        
        pagination_controls.controls.insert(0, prev_btn)
        pagination_controls.controls.append(next_btn)

    def change_page(delta):
        nonlocal current_page
        total = count_efemerides()
        total_pages = max(1, (total + efemerides_per_page - 1) // efemerides_per_page)
        new_page = max(1, min(total_pages, current_page + delta))
        if new_page != current_page:
            current_page = new_page
            load_data()

    def go_to_page(page_num):
        nonlocal current_page
        if page_num != current_page:
            current_page = page_num
            load_data()

    def add_efemeride_click(e):
        try:
            dia = int(dia_field.value)
            mes = int(mes_dropdown.value)
            año = int(año_field.value)
            descripcion = descripcion_field.value.strip()
            
            if not 1 <= dia <= 31:
                raise ValueError("Día debe estar entre 1 y 31")
            if not 1 <= mes <= 12:
                raise ValueError("Mes inválido")
            if not descripcion:
                raise ValueError("La descripción no puede estar vacía")
            
            add_efemeride(dia, mes, año, descripcion)
            
            # Limpiar campos
            dia_field.value = ""
            mes_dropdown.value = None
            año_field.value = ""
            descripcion_field.value = ""
            
            # Recargar datos
            current_page = 1
            load_data()
            
            # Mostrar mensaje de éxito
            show_message("Efeméride agregada correctamente", False)
            
        except ValueError as err:
            show_message(f"Error: {str(err)}")

    # Construir la interfaz
    view = ft.Column(
        controls=[
            ft.Text("Administrador de Efemérides", size=25, weight=ft.FontWeight.BOLD),
            message_display,
            ft.Card(
                ft.Container(
                    ft.Column([
                        ft.Text("Agregar Nueva Efeméride", size=18),
                        ft.Row([dia_field, mes_dropdown, año_field]),
                        descripcion_field,
                        ft.ElevatedButton("Agregar Efeméride", on_click=add_efemeride_click)
                    ], spacing=10),
                    padding=20
                ),
                elevation=5
            ),
            ft.Text("Efemérides Registradas", size=20),
            page_info,
            efemerides_list,
            ft.Container(pagination_controls, alignment=ft.alignment.center)
        ],
        spacing=20,
        scroll=ft.ScrollMode.AUTO,
        expand=True
    )

    # Cargar datos iniciales
    load_data()
    
    return view