import tkinter as tk
from .effects import apply_window_effects

_parent_stack = []
_active_root = None


def current_parent():
    if not _parent_stack:
        raise RuntimeError("Composables must be called inside an App() or layout block.")
    return _parent_stack[-1]


def push_parent(widget):
    _parent_stack.append(widget)


def pop_parent():
    _parent_stack.pop()


class Modifier:
    def __init__(self):
        self.pad_x = 0
        self.pad_y = 0
        self.fill = None
        self.expand = False

    def padding(self, x=0, y=None):
        self.pad_x = x
        self.pad_y = x if y is None else y
        return self

    def fill_max_width(self):
        self.fill = "x"
        self.expand = True
        return self

    def fill_max_size(self):
        self.fill = "both"
        self.expand = True
        return self


class State:
    def __init__(self, initial):
        self._value = initial
        self._listeners = []

    @property
    def value(self):
        return self._value

    @value.setter
    def value(self, new_val):
        self._value = new_val
        for callback in self._listeners:
            if _active_root is not None:
                _active_root.after(0, callback, new_val)
            else:
                callback(new_val)

    def bind(self, callback):
        self._listeners.append(callback)
        callback(self._value)


def App(title="ComposeTk", size="400x300", alpha=1.0, blur=False, content=None):
    global _active_root
    root = tk.Tk()
    _active_root = root
    root.title(title)
    root.geometry(size)

    apply_window_effects(root, alpha=alpha, blur=blur)

    push_parent(root)
    if content:
        content()
    pop_parent()

    root.mainloop()
    _active_root = None