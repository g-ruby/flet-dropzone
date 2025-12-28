import json
import flet as ft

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
        super().__init__(
            ref=ref, 
            width=width, 
            height=height, 
            visible=visible, 
            disabled=disabled, 
            data=data
        )
        self.content = content
        self._on_drag_enter = on_drag_enter
        self._on_drag_leave = on_drag_leave
        self._on_drop = on_drop

    def _get_control_name(self):
        # Это имя должно совпадать с тем, что ловит extension.dart
        return "Dropzone"

    def _get_children(self):
        return [self.content]

    # Внутренняя магия обработки ответа от Dart
    async def clean_response(self, e):
        if e.name == "drop":
            try:
                # Парсим JSON, который прислал Dart
                files_list = json.loads(e.data)
                # Подменяем данные события на чистый список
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

    # --- Свойства (Getters/Setters) для удобства пользователя ---

    @property
    def on_drop(self):
        return self._on_drop

    @on_drop.setter
    def on_drop(self, handler):
        self._on_drop = handler
        # Мы не вызываем self._add_event_handler здесь для "drop",
        # так как событие все равно придет в clean_response
        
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