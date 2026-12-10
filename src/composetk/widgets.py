import tkinter as tk
from .core import Modifier, State, current_parent, pop_parent, push_parent


def _draw_rounded_rect(canvas, x1, y1, x2, y2, radius, **kwargs):
    """Draws a smooth rounded rectangle on a tk.Canvas."""
    r = min(radius, (x2 - x1) / 2, (y2 - y1) / 2)
    points = [
        x1 + r, y1,
        x1 + r, y1,
        x2 - r, y1,
        x2 - r, y1,
        x2, y1,
        x2, y1 + r,
        x2, y1 + r,
        x2, y2 - r,
        x2, y2 - r,
        x2, y2,
        x2 - r, y2,
        x2 - r, y2,
        x1 + r, y2,
        x1 + r, y2,
        x1, y2,
        x1, y2 - r,
        x1, y2 - r,
        x1, y1 + r,
        x1, y1 + r,
        x1, y1,
    ]
    return canvas.create_polygon(points, smooth=True, **kwargs)


def _parent_bg(parent):
    """Matches the parent widget's background so Canvas corners don't show boxes."""
    try:
        return parent.cget("bg")
    except tk.TclError:
        return "#F0F0F0"


class Card:
    """A rounded surface container that wraps child widgets cleanly."""

    def __init__(
        self,
        modifier=None,
        radius=14,
        padding=16,
        bg="#FFFFFF",
        border_color="#E0E0E0",
    ):
        self.mod = modifier or Modifier()
        self.radius = radius
        self.inner_pad = padding
        self.bg = bg
        self.border_color = border_color

        parent = current_parent()
        self.canvas = tk.Canvas(
            parent,
            bg=_parent_bg(parent),
            highlightthickness=0,
            bd=0,
        )
        self.inner_frame = tk.Frame(self.canvas, bg=self.bg)
        self._window_id = self.canvas.create_window(
            self.inner_pad, self.inner_pad, window=self.inner_frame, anchor="nw"
        )

    def __enter__(self):
        self.canvas.pack(
            padx=self.mod.pad_x,
            pady=self.mod.pad_y,
            fill=self.mod.fill,
            expand=self.mod.expand,
        )
        push_parent(self.inner_frame)
        return self

    def __exit__(self, *args):
        pop_parent()
        self.inner_frame.bind("<Configure>", self._redraw)
        self.canvas.bind("<Configure>", self._redraw)

    def _redraw(self, _event=None):
        self.inner_frame.update_idletasks()
        req_w = self.inner_frame.winfo_reqwidth() + (self.inner_pad * 2)
        req_h = self.inner_frame.winfo_reqheight() + (self.inner_pad * 2)

        w = max(self.canvas.winfo_width(), req_w) if self.mod.fill in ("x", "both") else req_w
        h = max(self.canvas.winfo_height(), req_h) if self.mod.fill in ("y", "both") else req_h

        self.canvas.config(width=w, height=h)
        self.canvas.itemconfig(self._window_id, width=w - (self.inner_pad * 2))

        self.canvas.delete("card_bg")
        _draw_rounded_rect(
            self.canvas,
            1, 1, w - 1, h - 1,
            radius=self.radius,
            fill=self.bg,
            outline=self.border_color,
            width=1,
            tags="card_bg",
        )
        self.canvas.tag_lower("card_bg")


def Button(
    label,
    on_click,
    modifier=None,
    radius=10,
    bg="#2563EB",
    hover_bg="#3B82F6",
    pressed_bg="#1D4ED8",
    fg="#FFFFFF",
    font=("Segoe UI", 10, "bold"),
    pad_x=18,
    pad_y=10,
):
    """A custom Canvas-drawn rounded button with hover and click states."""
    mod = modifier or Modifier()
    parent = current_parent()

    canvas = tk.Canvas(
        parent,
        bg=_parent_bg(parent),
        highlightthickness=0,
        bd=0,
        cursor="hand2",
    )

    temp_id = canvas.create_text(0, 0, text=label, font=font)
    bbox = canvas.bbox(temp_id)
    canvas.delete(temp_id)

    text_w = (bbox[2] - bbox[0]) if bbox else 60
    text_h = (bbox[3] - bbox[1]) if bbox else 20
    width = text_w + (pad_x * 2)
    height = text_h + (pad_y * 2)
    canvas.config(width=width, height=height)

    state = {"hovered": False, "pressed": False}

    def render(fill_color):
        w = canvas.winfo_width() if canvas.winfo_width() > 1 else width
        h = canvas.winfo_height() if canvas.winfo_height() > 1 else height
        canvas.delete("all")
        _draw_rounded_rect(canvas, 1, 1, w - 1, h - 1, radius=radius, fill=fill_color, outline="")
        canvas.create_text(w / 2, h / 2, text=label, fill=fg, font=font)

    def on_enter(_):
        state["hovered"] = True
        render(pressed_bg if state["pressed"] else hover_bg)

    def on_leave(_):
        state["hovered"] = False
        render(bg)

    def on_press(_):
        state["pressed"] = True
        render(pressed_bg)

    def on_release(_):
        was_pressed = state["pressed"]
        state["pressed"] = False
        render(hover_bg if state["hovered"] else bg)
        if was_pressed and state["hovered"] and callable(on_click):
            on_click()

    canvas.bind("<Configure>", lambda _: render(hover_bg if state["hovered"] else bg))
    canvas.bind("<Enter>", on_enter)
    canvas.bind("<Leave>", on_leave)
    canvas.bind("<ButtonPress-1>", on_press)
    canvas.bind("<ButtonRelease-1>", on_release)

    canvas.pack(padx=mod.pad_x, pady=mod.pad_y, fill=mod.fill, expand=mod.expand)
    render(bg)
    return canvas


def Text(text, modifier=None, font=("Segoe UI", 11), color="#111827"):
    mod = modifier or Modifier()
    parent = current_parent()

    lbl = tk.Label(parent, font=font, fg=color, bg=_parent_bg(parent))
    lbl.pack(padx=mod.pad_x, pady=mod.pad_y, fill=mod.fill, expand=mod.expand)

    if isinstance(text, State):
        text.bind(lambda val: lbl.config(text=str(val)))
    else:
        lbl.config(text=str(text))
    return lbl


def TextField(state, modifier=None, font=("Segoe UI", 10), bg="#FFFFFF", fg="#111827"):
    mod = modifier or Modifier()
    parent = current_parent()

    entry = tk.Entry(
        parent,
        font=font,
        bg=bg,
        fg=fg,
        insertbackground=fg,
        relief="flat",
        highlightthickness=1,
        highlightbackground="#D1D5DB",
        highlightcolor="#2563EB",
    )
    entry.pack(
        padx=mod.pad_x,
        pady=mod.pad_y,
        fill=mod.fill,
        expand=mod.expand,
        ipady=6,
    )

    if isinstance(state, State):
        entry.insert(0, str(state.value))
        entry.bind("<KeyRelease>", lambda _: setattr(state, "value", entry.get()))
    return entry