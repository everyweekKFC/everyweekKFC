import flet as ft


def main(page: ft.Page):
    page.title = "MyFirstApp"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    greeting = ft.Text("Hello", size=32, weight=ft.FontWeight.BOLD)

    def change_text(e):
        greeting.value = "你好，世界！"

    page.add(
        ft.Column(
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=24,
            controls=[
                greeting,
                ft.Button("点我一下", on_click=change_text),
            ],
        )
    )


ft.run(main)
