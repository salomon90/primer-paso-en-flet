# views/view_item1.py
import flet as ft


def build_view_item1():
    return ft.Column(
        [
            ft.Text("Vista del Item 1", size=30, weight=ft.FontWeight.BOLD),
            ft.Text("Esta es la primera pantalla.", size=16),
            ft.ElevatedButton("Botón de ejemplo", on_click=lambda e: print("Botón 1")),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
    )