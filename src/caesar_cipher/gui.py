"""
©AngelaMos | 2026
gui.py

Tkinter GUI for the Caesar cipher with encryption and decryption sections

Provides a simple two-panel interface with input/output text areas,
key selector, and encrypt/decrypt buttons for each operation.

Connects to:
  cipher.py - CaesarCipher used for encrypt/decrypt operations
"""

import tkinter as tk
from tkinter import ttk

from caesar_cipher.cipher import CaesarCipher


class CaesarCipherApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Caesar Cipher")
        self.root.geometry("700x500")
        self.root.resizable(True, True)

        style = ttk.Style()
        style.configure("Title.TLabel", font=("Segoe UI", 14, "bold"))
        style.configure("Sub.TLabel", font=("Segoe UI", 10))

        notebook = ttk.Notebook(root)
        notebook.pack(fill="both", expand=True, padx=10, pady=10)

        encrypt_frame = ttk.Frame(notebook, padding=10)
        decrypt_frame = ttk.Frame(notebook, padding=10)

        notebook.add(encrypt_frame, text="  Encrypt  ")
        notebook.add(decrypt_frame, text="  Decrypt  ")

        self._build_encrypt_panel(encrypt_frame)
        self._build_decrypt_panel(decrypt_frame)

    def _build_key_row(self, parent: ttk.Frame) -> tk.IntVar:
        row = ttk.Frame(parent)
        row.pack(fill="x", pady=(0, 5))

        ttk.Label(row, text="Key:", style="Sub.TLabel").pack(side="left")

        key_var = tk.IntVar(value=3)
        key_spin = ttk.Spinbox(row, from_=-25, to=26, width=5, textvariable=key_var)
        key_spin.pack(side="left", padx=(5, 0))

        return key_var

    def _build_encrypt_panel(self, parent: ttk.Frame) -> None:
        ttk.Label(parent, text="Encryption", style="Title.TLabel").pack(anchor="w")

        ttk.Label(parent, text="Plaintext:", style="Sub.TLabel").pack(anchor="w", pady=(10, 2))
        input_text = tk.Text(parent, height=6, font=("Consolas", 11))
        input_text.pack(fill="both", expand=True)
        input_text.insert("1.0", "Hello, World!")

        key_var = self._build_key_row(parent)

        encrypt_btn = ttk.Button(parent, text="Encrypt", command=lambda: None)
        encrypt_btn.pack(pady=5)

        ttk.Label(parent, text="Ciphertext:", style="Sub.TLabel").pack(anchor="w")
        output_text = tk.Text(parent, height=6, font=("Consolas", 11), state="disabled")
        output_text.pack(fill="both", expand=True)

        def do_encrypt() -> None:
            plaintext = input_text.get("1.0", "end-1c")
            try:
                key = key_var.get()
                cipher = CaesarCipher(key=key)
                result = cipher.encrypt(plaintext)
                output_text.config(state="normal")
                output_text.delete("1.0", "end")
                output_text.insert("1.0", result)
                output_text.config(state="disabled")
            except ValueError as e:
                output_text.config(state="normal")
                output_text.delete("1.0", "end")
                output_text.insert("1.0", f"Error: {e}")
                output_text.config(state="disabled")

        encrypt_btn.config(command=do_encrypt)

    def _build_decrypt_panel(self, parent: ttk.Frame) -> None:
        ttk.Label(parent, text="Decryption", style="Title.TLabel").pack(anchor="w")

        ttk.Label(parent, text="Ciphertext:", style="Sub.TLabel").pack(anchor="w", pady=(10, 2))
        input_text = tk.Text(parent, height=6, font=("Consolas", 11))
        input_text.pack(fill="both", expand=True)
        input_text.insert("1.0", "Khoor, Zruog!")

        key_var = self._build_key_row(parent)

        decrypt_btn = ttk.Button(parent, text="Decrypt", command=lambda: None)
        decrypt_btn.pack(pady=5)

        ttk.Label(parent, text="Plaintext:", style="Sub.TLabel").pack(anchor="w")
        output_text = tk.Text(parent, height=6, font=("Consolas", 11), state="disabled")
        output_text.pack(fill="both", expand=True)

        def do_decrypt() -> None:
            ciphertext = input_text.get("1.0", "end-1c")
            try:
                key = key_var.get()
                cipher = CaesarCipher(key=key)
                result = cipher.decrypt(ciphertext)
                output_text.config(state="normal")
                output_text.delete("1.0", "end")
                output_text.insert("1.0", result)
                output_text.config(state="disabled")
            except ValueError as e:
                output_text.config(state="normal")
                output_text.delete("1.0", "end")
                output_text.insert("1.0", f"Error: {e}")
                output_text.config(state="disabled")

        decrypt_btn.config(command=do_decrypt)


def main() -> None:
    root = tk.Tk()
    CaesarCipherApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
