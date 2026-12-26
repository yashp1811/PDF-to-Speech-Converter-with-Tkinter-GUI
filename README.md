# PDF to Speech Converter

A Python desktop app that shows the text of a PDF and reads it aloud, page by page.

## Features

- Choose a PDF from a file dialog or pass its path on the command line
- Speech runs offline through your system's voices
- Reading happens in a background thread, so the window stays responsive
- `F11` toggles fullscreen and `Esc` leaves it

## Tech stack

Python, Tkinter, [pypdf](https://github.com/py-pdf/pypdf), [pyttsx3](https://github.com/nateshmbhat/pyttsx3)

## Run it

```bash
git clone https://github.com/yashp1811/PDF-to-Speech-Converter-with-Tkinter-GUI.git
cd PDF-to-Speech-Converter-with-Tkinter-GUI
pip install -r requirements.txt

python Speech.py                # opens a file dialog
python Speech.py document.pdf   # opens a specific file
```

On Linux you may also need the `python3-tk` and `espeak` packages.

## Limitations

Scanned PDFs contain images rather than text, so they need OCR before this app can read them.

## License

[MIT](LICENSE)
