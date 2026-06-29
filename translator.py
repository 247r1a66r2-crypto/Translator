import tkinter as tk
from tkinter import ttk, messagebox
from deep_translator import GoogleTranslator
from gtts import gTTS
import os

# --------------------------
# Language Data
# --------------------------

languages = [
    "english",
    "telugu",
    "hindi",
    "french",
    "spanish",
    "german",
    "arabic",
    "japanese",
    "korean",
    "chinese (simplified)"
]

language_codes = {
    "english": "en",
    "telugu": "te",
    "hindi": "hi",
    "french": "fr",
    "spanish": "es",
    "german": "de",
    "arabic": "ar",
    "japanese": "ja",
    "korean": "ko",
    "chinese (simplified)": "zh-cn"
}

# --------------------------
# Translate
# --------------------------

def translate_text():

    text = input_text.get("1.0", tk.END).strip()

    if not text:
        messagebox.showwarning(
            "Warning",
            "Please enter text."
        )
        return

    try:

        translated = GoogleTranslator(
            source=source_lang.get(),
            target=target_lang.get()
        ).translate(text)

        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, translated)

    except Exception as e:

        messagebox.showerror(
            "Translation Error",
            str(e)
        )

# --------------------------
# Copy Translation
# --------------------------

def copy_translation():

    text = output_text.get(
        "1.0",
        tk.END
    ).strip()

    if text:

        root.clipboard_clear()
        root.clipboard_append(text)

        messagebox.showinfo(
            "Copied",
            "Translated text copied."
        )

# --------------------------
# Speak Original Text
# --------------------------

def speak_input():

    text = input_text.get(
        "1.0",
        tk.END
    ).strip()

    if not text:
        return

    try:

        lang = language_codes.get(
            source_lang.get(),
            "en"
        )

        filename = "input_voice.mp3"

        tts = gTTS(
            text=text,
            lang=lang
        )

        tts.save(filename)

        os.startfile(filename)

    except Exception as e:

        messagebox.showerror(
            "Speech Error",
            str(e)
        )

# --------------------------
# Speak Translated Text
# --------------------------

def speak_translation():

    text = output_text.get(
        "1.0",
        tk.END
    ).strip()

    if not text:
        return

    try:

        lang = language_codes.get(
            target_lang.get(),
            "en"
        )

        filename = "translated_voice.mp3"

        tts = gTTS(
            text=text,
            lang=lang
        )

        tts.save(filename)

        os.startfile(filename)

    except Exception as e:

        messagebox.showerror(
            "Speech Error",
            str(e)
        )

# --------------------------
# Swap Languages
# --------------------------

def swap_languages():

    source = source_lang.get()
    target = target_lang.get()

    source_lang.set(target)
    target_lang.set(source)

# --------------------------
# Main Window
# --------------------------

root = tk.Tk()

root.title("Language Translator")
root.geometry("900x650")

title = tk.Label(
    root,
    text="Language Translator",
    font=("Arial", 20, "bold")
)

title.pack(pady=10)

input_label = tk.Label(
    root,
    text="Enter Text"
)

input_label.pack()

input_text = tk.Text(
    root,
    height=8,
    width=100
)

input_text.pack(pady=5)

lang_frame = tk.Frame(root)

lang_frame.pack(pady=10)

source_lang = ttk.Combobox(
    lang_frame,
    values=languages,
    width=20
)

source_lang.set("english")

source_lang.grid(
    row=0,
    column=0,
    padx=10
)

swap_button = tk.Button(
    lang_frame,
    text="⇄",
    command=swap_languages
)

swap_button.grid(
    row=0,
    column=1,
    padx=10
)

target_lang = ttk.Combobox(
    lang_frame,
    values=languages,
    width=20
)

target_lang.set("telugu")

target_lang.grid(
    row=0,
    column=2,
    padx=10
)

translate_button = tk.Button(
    root,
    text="Translate",
    width=20,
    command=translate_text
)

translate_button.pack(pady=10)

output_label = tk.Label(
    root,
    text="Translated Text"
)

output_label.pack()

output_text = tk.Text(
    root,
    height=8,
    width=100
)

output_text.pack(pady=5)

button_frame = tk.Frame(root)

button_frame.pack(pady=20)

speak_input_button = tk.Button(
    button_frame,
    text="Speak Original",
    width=18,
    command=speak_input
)

speak_input_button.grid(
    row=0,
    column=0,
    padx=10
)

copy_button = tk.Button(
    button_frame,
    text="Copy Translation",
    width=18,
    command=copy_translation
)

copy_button.grid(
    row=0,
    column=1,
    padx=10
)

speak_translation_button = tk.Button(
    button_frame,
    text="Speak Translation",
    width=18,
    command=speak_translation
)

speak_translation_button.grid(
    row=0,
    column=2,
    padx=10
)

root.mainloop()