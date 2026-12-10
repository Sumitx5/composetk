from composetk import Modifier, State


def test_state_updates_listeners():
    s = State(10)
    seen = []
    s.bind(seen.append)
    s.value = 25
    assert seen == [10, 25]


def test_modifier_chaining():
    mod = Modifier().padding(12, 20).fill_max_width()
    assert mod.pad_x == 12
    assert mod.pad_y == 20
    assert mod.fill == "x"
    assert mod.expand is True