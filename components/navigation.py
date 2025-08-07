# components/navigation.py
import flet as ft


def create_navigation_drawer(page, navigate_callback):
    def handle_dismissal(e):
        print("Drawer dismissed!")

    def handle_change(e):
        selected_index = e.control.selected_index
        print(f"Selected Index changed: {selected_index}")
        page.close(drawer)
        navigate_callback(selected_index)

    drawer = ft.NavigationDrawer(
        on_dismiss=handle_dismissal,
        on_change=handle_change,
        controls=[
            ft.Container(height=12),
            ft.NavigationDrawerDestination(
                label="Item 1",
                icon=ft.Icons.DOOR_BACK_DOOR_OUTLINED,
                selected_icon=ft.Icons.DOOR_BACK_DOOR,
            ),
            ft.Divider(thickness=2),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.MAIL_OUTLINED,
                label="Item 2",
                selected_icon=ft.Icons.MAIL,
            ),
            ft.Divider(thickness=2),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.PHONE_OUTLINED,
                label="Item 3",
                selected_icon=ft.Icons.PHONE,),
            ft.Divider(thickness=2),
            ft.NavigationDrawerDestination(
                icon=ft.Icons.PHONE_OUTLINED,
                label="Item 4",
                selected_icon=ft.Icons.PHONE,),
        ],
    )

    return drawer