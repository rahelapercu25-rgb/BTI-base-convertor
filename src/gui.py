import tkinter as tk
from tkinter import ttk, messagebox
import subprocess
import sys


def run_cli(args):
    cmd = [sys.executable, "-m", "src.cli"] + args
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        err = proc.stderr.strip() or proc.stdout.strip() or "Eroare la rulare."
        raise RuntimeError(err)
    return proc.stdout.strip()


class BtiGui(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("BTI Base Convertor")
        self.geometry("680x460")

        notebook = ttk.Notebook(self)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Tab 1: Conversie
        tab_conv = ttk.Frame(notebook, padding=10)
        notebook.add(tab_conv, text="Conversie")

        ttk.Label(tab_conv, text="Numar:").grid(row=0, column=0, sticky="w", pady=4)
        self.conv_val = ttk.Entry(tab_conv, width=24)
        self.conv_val.insert(0, "1011.101")
        self.conv_val.grid(row=0, column=1, sticky="w", pady=4)

        ttk.Label(tab_conv, text="Din baza (2-36):").grid(row=1, column=0, sticky="w", pady=4)
        self.conv_from = ttk.Entry(tab_conv, width=10)
        self.conv_from.insert(0, "2")
        self.conv_from.grid(row=1, column=1, sticky="w", pady=4)

        ttk.Label(tab_conv, text="In baza (2-36):").grid(row=2, column=0, sticky="w", pady=4)
        self.conv_to = ttk.Entry(tab_conv, width=10)
        self.conv_to.insert(0, "10")
        self.conv_to.grid(row=2, column=1, sticky="w", pady=4)

        self.conv_trace = tk.BooleanVar(value=True)
        ttk.Checkbutton(tab_conv, text="Arata pasii (--trace)", variable=self.conv_trace).grid(
            row=3, column=1, sticky="w", pady=4
        )
        ttk.Button(tab_conv, text="Converteste", command=self.on_convert).grid(
            row=4, column=1, sticky="w", pady=8
        )

        # Tab 2: Aritmetica
        tab_arith = ttk.Frame(notebook, padding=10)
        notebook.add(tab_arith, text="Adunare / Scadere")

        ttk.Label(tab_arith, text="Operatie:").grid(row=0, column=0, sticky="w", pady=4)
        self.op_var = tk.StringVar(value="--add")
        ttk.Combobox(tab_arith, textvariable=self.op_var, values=["--add", "--sub"], width=10, state="readonly").grid(
            row=0, column=1, sticky="w", pady=4
        )

        ttk.Label(tab_arith, text="Baza (2-36):").grid(row=1, column=0, sticky="w", pady=4)
        self.arith_base = ttk.Entry(tab_arith, width=10)
        self.arith_base.insert(0, "16")
        self.arith_base.grid(row=1, column=1, sticky="w", pady=4)

        ttk.Label(tab_arith, text="Termen 1:").grid(row=2, column=0, sticky="w", pady=4)
        self.term1 = ttk.Entry(tab_arith, width=24)
        self.term1.insert(0, "1A.4")
        self.term1.grid(row=2, column=1, sticky="w", pady=4)

        ttk.Label(tab_arith, text="Termen 2:").grid(row=3, column=0, sticky="w", pady=4)
        self.term2 = ttk.Entry(tab_arith, width=24)
        self.term2.insert(0, "0.C")
        self.term2.grid(row=3, column=1, sticky="w", pady=4)

        self.arith_trace = tk.BooleanVar(value=True)
        ttk.Checkbutton(tab_arith, text="Arata pasii (--trace)", variable=self.arith_trace).grid(
            row=4, column=1, sticky="w", pady=4
        )
        ttk.Button(tab_arith, text="Calculeaza", command=self.on_arith).grid(
            row=5, column=1, sticky="w", pady=8
        )

        # Zona rezultate
        ttk.Label(self, text="Rezultat / Trace:").pack(anchor="w", padx=12)
        self.output = tk.Text(self, height=11, wrap="word")
        self.output.pack(fill="both", expand=True, padx=10, pady=(2, 10))

    def show_output(self, text):
        self.output.delete("1.0", "end")
        self.output.insert("1.0", text)

    def on_convert(self):
        args = [
            "--convert", self.conv_val.get().strip(),
            "--from", self.conv_from.get().strip(),
            "--to", self.conv_to.get().strip(),
        ]
        if self.conv_trace.get():
            args.append("--trace")
        try:
            self.show_output(run_cli(args))
        except Exception as exc:
            messagebox.showerror("Eroare", str(exc))

    def on_arith(self):
        args = [
            self.op_var.get().strip(),
            self.term1.get().strip(),
            self.term2.get().strip(),
            "--base", self.arith_base.get().strip(),
        ]
        if self.arith_trace.get():
            args.append("--trace")
        try:
            self.show_output(run_cli(args))
        except Exception as exc:
            messagebox.showerror("Eroare", str(exc))


if __name__ == "__main__":
    BtiGui().mainloop()
