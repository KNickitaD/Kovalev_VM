from textual import on
from vm.uvm_asm import full_asm
from uvm_interp import execute
from textual.app import App, ComposeResult
from textual.widgets import Button, TextArea

DEMO = """
load_const;1
load_const;0
load_const;42
write_value;
load_const;42
load_const;0
equals;0
write_value;
""".strip()

TEMPLATE = """
stack: %s
memory: %s
bytecode: %s
""".strip()

class ClockApp(App):
    CSS = """
    Screen { align: center middle; }
    Digits { width: auto; }
    """

    def compose(self) -> ComposeResult:
        yield TextArea(text=DEMO, id="input")
        yield Button(label="start", id="main")
        yield TextArea(id="output", text=" ")

    @on(Button.Pressed, "#main")
    def click(self) -> None:
        program = self.query_one("#input").text   
        bytecode, IR = full_asm(program)
        textcode = " ".join([hex(i) for i in bytecode])
        stack, memory=execute(bytecode)
        self.query_one("#output").text = TEMPLATE % (stack, memory, textcode)

app = ClockApp()
app.run()


# таюлица с описание тестирования модулей