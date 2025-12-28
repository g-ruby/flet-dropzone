import json
import flet as ft

# !!! ВОТ ЭТА СТРОКА КРИТИЧЕСКИ ВАЖНА !!!
# Она сообщает Flet, что этот класс называется "Dropzone"
@ft.control("Dropzone")
class Dropzone(ft.Control):
    """
    Dropzone control allows the user to drag and drop files into the app.
    Works on Desktop (Windows, macOS, Linux) via desktop_drop package.
    """
    def __init__(
        self,
        content: ft.Control,
        on_drag_enter=None,
        on_drag_leave=None,
        on_drop=None,
        # Стандартные параметры
        ref=None,
        width=None,
        height=None,
        visible=None,
        disabled=None,
        data=None,
    ):
        # В super() передаем только базовые параметры
        super().__init__(
            ref=ref, 
            visible=visible, 
            disabled=disabled, 
            data=data
        )
        
        # Размеры устанавливаем отдельно, так как их нет в конструкторе базового Control
        self.width = width
        self.height = height
        
        self.content = content
        self._on_drag_enter = on_drag_enter
        self._on_drag_leave = on_drag_leave
        self._on_drop = on_drop

    # Этот метод обязателен для custom controls, 
    # он дублирует имя из декоратора для внутренней логики
    def _get_control_name(self):
        return "Dropzone"

    def _get_children(self):
        return [self.content]

    # Обработка событий от Dart стороны
    async def clean_response(self, e):
        if e.name == "drop":
            try:
                files_list = json.loads(e.data)
                e.data = files_list
                if self._on_drop:
                    await self._on_drop(e)
            except json.JSONDecodeError:
                print(f"Error decoding Dropzone data: {e.data}")
                
        elif e.name == "enter":
            if self._on_drag_enter:
                await self._on_drag_enter(e)
                
        elif e.name == "leave":
            if self._on_drag_leave:
                await self._on_drag_leave(e)

    # --- Properties ---

    @property
    def on_drop(self):
        return self._on_drop

    @on_drop.setter
    def on_drop(self, handler):
        self._on_drop = handler

    @property
    def on_drag_enter(self):
        return self._on_drag_enter

    @on_drag_enter.setter
    def on_drag_enter(self, handler):
        self._on_drag_enter = handler

    @property
    def on_drag_leave(self):
        return self._on_drag_leave

    @on_drag_leave.setter
    def on_drag_leave(self, handler):
        self._on_drag_leave = handler