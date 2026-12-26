"""Show the text of a PDF in a window and read it aloud."""
import queue
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext


def extract_pages(pdf_path):
    """Return the text of each page that contains any."""
    from pypdf import PdfReader
    pages = (page.extract_text() or "" for page in PdfReader(pdf_path).pages)
    return [text for text in pages if text.strip()]


def read_aloud(pdf_path, messages):
    """Worker thread: send page text to the window, then speak it."""
    try:
        import pyttsx3
        pages = extract_pages(pdf_path)
        if not pages:
            messages.put(("error", "No readable text found. Scanned PDFs need OCR first."))
            return
        engine = pyttsx3.init()
        for text in pages:
            messages.put(("text", text + "\n\n"))
            engine.say(text)
            engine.runAndWait()
    except Exception as error:
        messages.put(("error", str(error)))


def start_gui(pdf_path=None):
    window = tk.Tk()
    window.title("PDF to Speech")
    pdf_path = pdf_path or filedialog.askopenfilename(
        title="Choose a PDF", filetypes=[("PDF files", "*.pdf")])
    if not pdf_path:
        window.destroy()
        return

    text_widget = scrolledtext.ScrolledText(window, wrap=tk.WORD, width=60, height=20)
    text_widget.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

    def toggle_fullscreen(_event=None):
        window.attributes("-fullscreen", not window.attributes("-fullscreen"))

    window.bind("<F11>", toggle_fullscreen)
    window.bind("<Escape>", lambda _event: window.attributes("-fullscreen", False))

    # Tkinter is not thread-safe, so the worker only talks to the window via a queue.
    messages = queue.Queue()

    def poll():
        while not messages.empty():
            kind, content = messages.get()
            if kind == "text":
                text_widget.insert(tk.END, content)
            else:
                messagebox.showerror("PDF to Speech", content)
        window.after(100, poll)

    threading.Thread(target=read_aloud, args=(pdf_path, messages), daemon=True).start()
    poll()
    window.mainloop()


if __name__ == "__main__":
    start_gui(sys.argv[1] if len(sys.argv) > 1 else None)
