import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext

import uvm_kovalev
import uvm_kovalev_inter


class UVMApp:
    def __init__(self, root):
        self.root = root
        root.title("UVM Kovalev")

        self.asm_path = None
        self.bytecode = None

        # ===== Buttons =====
        tk.Button(root, text="Open ASM", command=self.open_asm).pack(pady=2)
        tk.Button(root, text="Assemble", command=self.assemble).pack(pady=2)
        tk.Button(root, text="Execute", command=self.execute).pack(pady=2)

        # ===== Range =====
        frame = tk.Frame(root)
        frame.pack()
        tk.Label(frame, text="Memory range:").pack(side=tk.LEFT)
        self.range_entry = tk.Entry(frame, width=10)
        self.range_entry.insert(0, "0-20")
        self.range_entry.pack(side=tk.LEFT)

        # ===== Output =====
        self.output = scrolledtext.ScrolledText(root, width=80, height=25)
        self.output.pack(padx=5, pady=5)

    def log(self, text):
        self.output.insert(tk.END, text + "\n")
        self.output.see(tk.END)

    def open_asm(self):
        path = filedialog.askopenfilename(filetypes=[("ASM files", "*.asm")])
        if path:
            self.asm_path = path
            self.log(f"Loaded ASM: {path}")

    def assemble(self):
        if not self.asm_path:
            messagebox.showerror("Error", "No ASM file selected")
            return

        with open(self.asm_path) as f:
            text = f.read()

        IR = uvm_kovalev.parse(text)
        self.bytecode = uvm_kovalev.asm(IR)

        self.log("IR:")
        for inst in IR:
            self.log(str(inst))

        self.log("\nBytecode:")
        for i in range(0, len(self.bytecode), 6):
            self.log(" ".join(hex(b) for b in self.bytecode[i:i+6]))

    def execute(self):
        if not self.bytecode:
            messagebox.showerror("Error", "Assemble first")
            return

        lo, hi = uvm_kovalev_inter.parse_range(self.range_entry.get())
        akk, memory = uvm_kovalev_inter.execute(self.bytecode)

        self.log("\nExecution result:")
        self.log(f"akk = {akk}")

        for i in range(lo, hi + 1):
            self.log(f"mem[{i}] = {memory[i]}")


if __name__ == "__main__":
    root = tk.Tk()
    app = UVMApp(root)
    root.mainloop()
