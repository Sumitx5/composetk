# ComposeTk

A **Jetpack Compose-inspired** declarative UI library for Python Tkinter. Write clean, nested UIs with reactive `State`, chainable `Modifier`s, and zero third-party dependencies.

## Installation

> [!NOTE]
> Will be released soon

> [!WARNING]
> If you get a `ModuleNotFoundError: No module named 'tkinter'` error after importing `composetk`, your Python environment was installed without Tcl/Tk support. Install it using your system package manager:
> - **Ubuntu / Debian:** `sudo apt install python3-tk`
> - **Fedora:** `sudo dnf install python3-tkinter`
> - **Arch Linux:** `sudo pacman -S tk`
> - **macOS (Homebrew):** `brew install python-tk`

```bash
pip install composetk
```

## Quick Start

```python
from composetk import App, Column, Row, Text, Button, State, Modifier

def CounterScreen():
    count = State(0)

    with Column(Modifier().padding(20)):
        Text("ComposeTk Counter", Modifier().padding(y=8))
        Text(count, Modifier().padding(y=8))

        with Row(Modifier().padding(y=8)):
            Button("Decrement", on_click=lambda: setattr(count, "value", count.value - 1))
            Button("Increment", on_click=lambda: setattr(count, "value", count.value + 1))

App(title="ComposeTk Demo", size="360x220", content=CounterScreen)
```

## Features
- **Declarative Context Layouts:** `with Column():` and `with Row():` replace manual `.pack()` management.
- **Reactive `State`:** UI widgets automatically update when `state.value` changes.
- **Chainable `Modifier`:** Configure padding, fill, and expansion fluently.
- **Window Effects:** Built-in support for window `alpha` transparency and Windows `blur`.