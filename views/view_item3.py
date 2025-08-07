# views/view_item3.py
import flet as ft


def build_view_item3():
    return ft.Column(
        [
            ft.Text("Vista del Item 3", size=30, weight=ft.FontWeight.BOLD),
            ft.Text("Llamadas o contactos.", size=16),
            ft.Icon(ft.Icons.PHONE, size=50, color=ft.Colors.GREEN_500),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
    )