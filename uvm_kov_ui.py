from textual import on
from uvm_asm import full_asm
from uvm_interp import execute
from textual.app import App, ComposeResult
from textual.widgets import Button, TextArea

DEMO = """
load 997
loadmem 0
store 1
sgn 0 1
""".strip()

class UVMApp(App):
    def compose(self) -> ComposeResult:
        yield TextArea(text=DEMO, id="input")
        yield Button(label="Run", id="run")
        yield TextArea(id="output")

    @on(Button.Pressed, "#run")
    def run_vm(self):
        program = self.query_one("#input").text
        bytecode, IR = full_asm(program)
        akk, memory = execute(bytecode)

        self.query_one("#output").text = (
            f"IR:\n{IR}\n\n"
            f"Bytecode:\n{' '.join(hex(b) for b in bytecode)}\n\n"
            f"Accumulator:\n{akk}\n\n"
            f"Memory:\n{memory}"
        )

UVMApp().run()
