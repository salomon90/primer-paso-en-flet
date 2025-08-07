# main.py
import flet as ft

from views.view_item1 import build_view_item1
from views.view_item2 import build_view_item2
from views.view_item3 import build_view_item3
from views.view_item4 import build_view_item4
from components.navigation import create_navigation_drawer


def main(page: ft.Page):
    page.window.width = 480
    page.window.height = 750
    page.window.resizable = True
    page.window.title_bar_buttons_hidden = True
    page.title = "App Modular con Flet"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = ft.Colors.BLUE_GREY_900


    # === Definir la función de navegación ===
    def navigate_to(index):
        content_area.content = get_view(index, page)
        page.update()

    # === Crear el drawer ===
    drawer = create_navigation_drawer(page, navigate_to)

    # === Contenedor de contenido principal ===
    content_area = ft.Container(expand=True)

    # === Botón para abrir el drawer ===
    menu_button = ft.IconButton(
        icon=ft.Icons.MENU,
        tooltip="Menú",
        on_click=lambda e: page.open(drawer),
    )

    # === AppBar con el botón de menú ===
    page.appbar = ft.AppBar(
        leading=menu_button,
        title=ft.Text("APP Todo En Uno"),
        center_title=False,
        bgcolor=ft.Colors.BLUE_500,
        actions=[
            ft.IconButton(ft.Icons.SEARCH),
            ft.IconButton(ft.Icons.MORE_VERT),
        ],
    )

    # === Mostrar vista inicial ===
    navigate_to(0)

    # === Layout principal: drawer + contenido ===
    page.add(
        ft.Row(
            [
                # El drawer se pasa aquí aunque no se "vea" directamente
                # porque se abre con page.open()
                content_area,
            ],
            expand=True,
        )
    )

    # Necesario: definir page.drawer para que funcione page.open()
    page.drawer = drawer  # ⚠️ ¡Muy importante!

    page.update()


def get_view(index, page):
    views = {
        0: build_view_item1(),
        1: build_view_item2(),
        2: build_view_item3(),
        3: build_view_item4(page),
     
    }
    return views.get(index, ft.Text("Vista no encontrada"))


if __name__ == "__main__":
    ft.app(target=main)