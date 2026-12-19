from composetk import App, Card, Button, Column, Modifier, Row, Spacer, State, Text


def MainScreen():
    count = State(0)

    with Column(Modifier().padding(24)):
        with Card(
            Modifier()
            .padding(20)
                  , bg="#ff0000"):
            Text("Jetpack Compose Style in Tkinter", Modifier().padding(y=6), font=("Segoe UI",11,"bold"))
            Text(count, Modifier().padding(y=10))

        with Card(border_color="#000000", bg="#AFD4AF"):
            with Row(Modifier().padding(y=6)):

                Button("Decrement",bg="#FF0000",hover_bg="#FF0044", on_click=lambda: setattr(count, "value", count.value - 1))
                Spacer(width=10)
                Button("Increment", on_click=lambda: setattr(count, "value", count.value + 1))


if __name__ == "__main__":
    App(title="ComposeTk Demo", size="480x360", icon="showcase/screenshots/test_ui.png", content=MainScreen)