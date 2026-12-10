from tkinter import ttk
from .core import Modifier, State, current_parent


def Text(text, modifier=None):
    mod = modifier or Modifier()
    lbl = ttk.Label(current_parent())
    lbl.pack(padx=mod.pad_x, pady=mod.pad_y, fill=mod.fill, expand=mod.expand)

    if isinstance(text, State):
        text.bind(lambda val: lbl.config(text=str(val)))
    else:
        lbl.config(text=str(text))
    return lbl


def Button(label, on_click, modifier=None):
    mod = modifier or Modifier()
    btn = ttk.Button(current_parent(), text=label, command=on_click)
    btn.pack(padx=mod.pad_x, pady=mod.pad_y, fill=mod.fill, expand=mod.expand)
    return btn


def TextField(state, modifier=None):
    mod = modifier or Modifier()
    entry = ttk.Entry(current_parent())
    entry.pack(padx=mod.pad_x, pady=mod.pad_y, fill=mod.fill, expand=mod.expand)

    if isinstance(state, State):
        entry.insert(0, str(state.value))
        entry.bind("<KeyRelease>", lambda _: setattr(state, "value", entry.get()))
    return entry