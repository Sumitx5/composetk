# Main Core Modifier to Change size of all Widgets

import os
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
        # Spacing & Packing
        self.pad_x = 0
        self.pad_y = 0
        self.inner_pad_x = 0
        self.inner_pad_y = 0
        self.fill = None
        self.expand = False
        self.anchor = None

        # Sizing
        self._width = None
        self._height = None

        # Appearance
        self.bg = None
        self.border_color = None
        self.border_width = 0

        # Interaction
        self.on_click = None
        self._cursor = None

        # Scroll flag
        self.scroll_y = False
        self.scroll_x = False

    # Spacing
    def padding(self, x=0, y=None):
        self.pad_x = x
        self.pad_y = x if y is None else y
        return self

    def inner_padding(self, x=0, y=None):
        self.inner_pad_x = x
        self.inner_pad_y = x if y is None else y
        return self

    # Sizing & Filling
    def width(self, w):
        self._width = w
        return self

    def height(self, h):
        self._height = h
        return self

    def size(self, width, height=None):
        self._width = width
        self._height = width if height is None else height
        return self

    def fill_max_width(self):
        self.fill = "both" if self.fill == "y" else "x"
        self.expand = True
        return self

    def fill_max_height(self):
        self.fill = "both" if self.fill == "x" else "y"
        self.expand = True
        return self

    def fill_max_size(self):
        self.fill = "both"
        self.expand = True
        return self

    # Alignment & Weight
    def align(self, anchor="center"):
        """Tkinter anchors: 'n', 's', 'e', 'w', 'nw', 'ne', 'sw', 'se', 'center'."""
        self.anchor = anchor
        return self

    def weight(self, expand=True):
        """Makes a widget expand to take up remaining space in a Row/Column."""
        self.expand = bool(expand)
        return self

    # Looks
    def background(self, color):
        self.bg = color
        return self

    def border(self, color="#CCCCCC", width=1):
        self.border_color = color
        self.border_width = width
        return self

    # Interactive
    def clickable(self, on_click):
        self.on_click = on_click
        if not self._cursor:
            self._cursor = "hand2"
        return self

    def cursor(self, cursor_name="hand2"):
        self._cursor = cursor_name
        return self

    # Scroll States 
    def vertical_scroll(self):
        self.scroll_y = True
        return self

    def horizontal_scroll(self):
        self.scroll_x = True
        return self

    @property
    def scrollable(self):
        return self.scroll_y or self.scroll_x

    # Apply Helpers
    def apply_to(self, widget, pack=True, side=None):
        """Applies styling, sizing, click events, and optional packing to any tk widget."""
        # Sizing & Background
        for opt, val in (
            ("bg", self.bg),
            ("width", self._width),
            ("height", self._height),
            ("cursor", self._cursor),
        ):
            if val is not None:
                try:
                    widget.config(**{opt: val})
                except tk.TclError:
                    pass

        # Border
        if self.border_width > 0 and self.border_color:
            try:
                widget.config(
                    highlightthickness=self.border_width,
                    highlightbackground=self.border_color,
                    highlightcolor=self.border_color,
                )
            except tk.TclError:
                pass

        # Clickable
        if callable(self.on_click):
            widget.bind("<Button-1>", lambda _e: self.on_click())

        # Pack
        if pack:
            pack_kwargs = {
                "padx": self.pad_x,
                "pady": self.pad_y,
                "ipadx": self.inner_pad_x,
                "ipady": self.inner_pad_y,
                "fill": self.fill,
                "expand": self.expand,
            }
            if side is not None:
                pack_kwargs["side"] = side
            if self.anchor is not None:
                pack_kwargs["anchor"] = self.anchor
            widget.pack(**pack_kwargs)

        return widget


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

# Prase the Size of Window(acc to given Value)
def _parse_size(value):
    """Accepts either 'WxH' string (e.g. '300x200') or (width, height) tuple."""
    if isinstance(value, str):
        w, h = value.lower().split("x")
        return int(w.strip()), int(h.strip())
    return int(value[0]), int(value[1])

# Main App Loop
def App(
    title="ComposeTk",
    size="400x300",
    min_size=None,
    max_size=None,
    resizable=True,
    icon=None,
    alpha=1.0,
    blur=False,
    content=None,
):
    global _active_root
    root = tk.Tk()
    _active_root = root
    root.title(title)
    root.geometry(size)

    # Window resizing behavior
    if isinstance(resizable, tuple):
        root.resizable(bool(resizable[0]), bool(resizable[1]))
    else:
        root.resizable(bool(resizable), bool(resizable))

    if min_size is not None:
        min_w, min_h = _parse_size(min_size)
        root.minsize(min_w, min_h)

    if max_size is not None:
        max_w, max_h = _parse_size(max_size)
        root.maxsize(max_w, max_h)

    if icon and os.path.exists(icon):
        if icon.lower().endswith(".ico"):
            root.iconbitmap(icon)
        else:
            img = tk.PhotoImage(file=icon)
            root.iconphoto(True, img)
            root._icon_img = img

    apply_window_effects(root, alpha=alpha, blur=blur)

    push_parent(root)
    if content:
        content()
    pop_parent()

    root.mainloop()
    _active_root = None