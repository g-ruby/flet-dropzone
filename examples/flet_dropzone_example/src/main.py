import flet as ft
# Пользователь просто импортирует ваш класс
from flet_dropzone import Dropzone 

async def main(page: ft.Page):
    
    # 1. Функция пользователя (получает готовый список, никаких JSON!)
    async def my_drop_event(e):
        for file_path in e.data:
            print(f"User got file: {file_path}")
            page.add(ft.Text(file_path))

    # 2. Создание контрола
    drop_area = Dropzone(
        content=ft.Container(bgcolor="blue", width=200, height=200),
        on_dropped=my_drop_event
    )

    page.add(drop_area)

ft.run(main)