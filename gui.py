import tkinter as tk
from tkinter import scrolledtext
from commands import execute
from voice import speak


def send_command():
    command = entry.get().strip().lower()
    entry.delete(0, tk.END)

    if command == "":
        return

    output_box.insert(tk.END, "You: " + command + "\n")

    if "exit" in command:
        response = "Goodbye!"
        output_box.insert(tk.END, "Assistant: " + response + "\n\n")
        speak(response)
        return

    response = execute(command)

    output_box.insert(tk.END, "Assistant: " + response + "\n\n")
    output_box.yview(tk.END)

    speak(response)

    with open("history.txt", "a") as f:
        f.write(command + "\n")


def run_gui():
    global entry, output_box

    window = tk.Tk()
    window.title("AI Assistant")
    window.geometry("600x500")

    # Output box
    output_box = scrolledtext.ScrolledText(window, wrap=tk.WORD, font=("Arial", 12))
    output_box.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    # Input frame
    frame = tk.Frame(window)
    frame.pack(fill=tk.X, padx=10, pady=5)

    entry = tk.Entry(frame, font=("Arial", 12))
    entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)

    send_btn = tk.Button(frame, text="Send", width=10, command=send_command)
    send_btn.pack(side=tk.RIGHT)

    # Enter key support
    entry.bind("<Return>", lambda event: send_command())

    window.mainloop()