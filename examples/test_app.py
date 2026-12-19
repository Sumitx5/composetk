from composetk import App, Card, Text, Button, widgets, State
    
def Main_Win():
    a = State(0)
    def button_clk():
        setattr(a, "value", a.value + 1)
        print(f"Button Clicked {a.value}")
    with Card():
        Text(a)
        widgets.Button("Clickable", on_click=button_clk)

App(title="Test App", size="480x360", content=Main_Win)