import tkinter as tk
from tkinter import filedialog, messagebox
from pdf2docx import Converter
import sys, os

def select_pdf():
    file_path = filedialog.askopenfilename(
        title="Select PDF file",
        filetypes=[("PDF files", "*.pdf")]
    )
    if file_path:
        pdf_path.set(file_path)

def convert_file():
    input_file = pdf_path.get()
    if not input_file:
        messagebox.showerror("Error", "Please select a PDF file first!")
        return

    output_file = filedialog.asksaveasfilename(
        defaultextension=".docx",
        filetypes=[("Word Document", "*.docx")],
        title="Save as"
    )

    if output_file:
        try:
            cv = Converter(input_file)
            cv.convert(output_file, start=0, end=None)
            cv.close()
            messagebox.showinfo("Success", f"✅ Converted:\n{output_file}")
        except Exception as e:
            messagebox.showerror("Error", f"Conversion failed:\n{e}")

# GUI oynasi
root = tk.Tk()
root.title("PDF → DOCX Converter")
root.geometry("420x200")

pdf_path = tk.StringVar()

tk.Label(root, text="PDF file:").pack(pady=5)
tk.Entry(root, textvariable=pdf_path, width=40).pack(pady=5)
tk.Button(root, text="Browse", command=select_pdf).pack(pady=5)
tk.Button(root, text="Convert to DOCX", command=convert_file, bg="green", fg="white").pack(pady=10)

# Platformga mos ikonka qo‘shish
if sys.platform.startswith("win"):
    try:
        root.iconbitmap(default="icon.ico")
    except:
        pass
elif sys.platform.startswith("darwin"):  # Mac
    root.createcommand('::tk::mac::Quit', root.quit)

root.mainloop()
