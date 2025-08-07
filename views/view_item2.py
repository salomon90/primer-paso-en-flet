# views/view_item2.py
import flet as ft
import time

def build_view_item2():
    return ft.Column(
        [
            ft.Text("Vista del Item 2", size=30, weight=ft.FontWeight.BOLD),
            ft.Text("Aquí va el contenido del correo o mensajes.", size=16),
            ft.Icon(ft.Icons.MAIL, size=50, color=ft.Colors.RED_500),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        expand=True,
    )