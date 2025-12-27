import json
from typing import Any, Callable, List, Optional
import flet as ft
# !!! ВАЖНО: импортируем control
from flet.controls.control import Control
from flet.controls.control_event import ControlEvent

class DropzoneDropEvent(ControlEvent):
    def __init__(self, e: ControlEvent):
        super().__init__(e.target, e.name, e.data, e.control, e.page)
        d = json.loads(e.data) if e.data else {}
        self.files: List[Any] = d.get("files", [])

# !!! ВАЖНО: Декоратор должен быть здесь
@ft.control("flet_dropzone")
class Dropzone(Control):
    def __init__(
        self,
        content: Optional[Control] = None,
        on_dropped: Optional[Callable[[DropzoneDropEvent], None]] = None,
        on_entered: Optional[Callable[[ControlEvent], None]] = None,
        on_exited: Optional[Callable[[ControlEvent], None]] = None,
        visible: bool = True,
        disabled: bool = False,
        data: Any = None,
        expand: bool | int = False,
        opacity: float = 1.0,
    ):
        super().__init__()
        
        self._type = "flet_dropzone"
        
        self.content = content
        self.visible = visible
        self.disabled = disabled
        self.data = data
        self.expand = expand
        self.opacity = opacity
        
        self._on_dropped_handler = on_dropped
        self._on_entered_handler = on_entered
        self._on_exited_handler = on_exited

    def before_update(self):
        super().before_update()
        pass

    def on_event(self, e: ControlEvent):
        if e.name == "dropped" and self._on_dropped_handler:
            self._on_dropped_handler(DropzoneDropEvent(e))
        elif e.name == "entered" and self._on_entered_handler:
            self._on_entered_handler(e)
        elif e.name == "exited" and self._on_exited_handler:
            self._on_exited_handler(e)