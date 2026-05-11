import flet as ft

def main(page: ft.Page):
    page.title = "Mi app"
    page.add(ft.Text("Hola mundo "))


ft.app(target=main)