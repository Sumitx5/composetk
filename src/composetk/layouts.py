from tkinter import ttk
from .core import Modifier, current_parent, pop_parent, push_parent


class _Container:
    def __init__(self, side, modifier=None):
        self.side = side
        self.mod = modifier or Modifier()
        self.frame = ttk.Frame(current_parent())

    def __enter__(self):
        self.frame.pack(
            side=self.side,
            padx=self.mod.pad_x,
            pady=self.mod.pad_y,
            fill=self.mod.fill,
            expand=self.mod.expand,
        )
        push_parent(self.frame)
        return self

    def __exit__(self, *args):
        pop_parent()


def Column(modifier=None):
    return _Container(side="top", modifier=modifier)


def Row(modifier=None):
    return _Container(side="left", modifier=modifier)


def Spacer(width=0, height=0):
    frame = ttk.Frame(current_parent(), width=width, height=height)
    frame.pack()