import tkinter as tk
from tkinter import filedialog, messagebox
import fitz  # PyMuPDF
import pyttsx3

# ---------------- PDF to Text ----------------
def extract_text(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

# ---------------- Convert Text to Audio ----------------
def convert_to_audio():
    pdf_path = filedialog.askopenfilename(
        title="Select PDF File",
        filetypes=[("PDF Files", "*.pdf")]
    )

    if not pdf_path:
        return

    try:
        text = extract_text(pdf_path)

        if text.strip() == "":
            messagebox.showerror("Error", "No readable text found in this PDF.")
            return

        engine = pyttsx3.init()
        engine.setProperty('rate', 160)

        save_path = filedialog.asksaveasfilename(
            defaultextension=".mp3",
            filetypes=[("MP3 Audio", "*.mp3")],
            title="Save Audiobook As"
        )

        if save_path:
            engine.save_to_file(text, save_path)
            engine.runAndWait()
            messagebox.showinfo("Success", "Audiobook saved successfully!")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# ---------------- Tkinter GUI ----------------
window = tk.Tk()
window.title("PDF to Audiobook Converter (Offline)")
window.geometry("400x250")
window.resizable(False, False)

label = tk.Label(window, text="PDF to Audiobook Converter", font=("Arial", 16))
label.pack(pady=20)

btn = tk.Button(
    window,
    text="Select PDF & Convert to Audio",
    font=("Arial", 14),
    command=convert_to_audio
)
btn.pack(pady=20)

window.mainloop()
