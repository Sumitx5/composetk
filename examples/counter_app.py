from composetk import App, Button, Column, Modifier, Row, Spacer, State, Text


def MainScreen():
    count = State(0)

    with Column(Modifier().padding(24)):
        Text("Jetpack Compose Style in Tkinter", Modifier().padding(y=6))
        Text(count, Modifier().padding(y=10))

        with Row(Modifier().padding(y=6)):
            Button("Decrement",bg="#FF0000",hover_bg="#FF0044", on_click=lambda: setattr(count, "value", count.value - 1))
            Spacer(width=10)
            Button("Increment", on_click=lambda: setattr(count, "value", count.value + 1))


if __name__ == "__main__":
    App(title="ComposeTk Demo", size="360x200", content=MainScreen)