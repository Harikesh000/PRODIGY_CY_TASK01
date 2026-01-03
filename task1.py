import tkinter as tk
from tkinter import messagebox

# ---------------- Caesar Cipher Logic ----------------
def caesar_cipher(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

# ---------------- Button Functions ----------------
def encrypt_text():
    try:
        shift = int(shift_entry.get())
        text = input_text.get("1.0", tk.END)

        output_text.config(state=tk.NORMAL)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, caesar_cipher(text, shift))
        output_text.config(state=tk.DISABLED)
    except ValueError:
        messagebox.showerror("Error", "Shift value must be a number")

def decrypt_text():
    try:
        shift = int(shift_entry.get())
        text = input_text.get("1.0", tk.END)

        output_text.config(state=tk.NORMAL)
        output_text.delete("1.0", tk.END)
        output_text.insert(tk.END, caesar_cipher(text, -shift))
        output_text.config(state=tk.DISABLED)
    except ValueError:
        messagebox.showerror("Error", "Shift value must be a number")

def copy_input():
    root.clipboard_clear()
    root.clipboard_append(input_text.get("1.0", tk.END))

def copy_output():
    root.clipboard_clear()
    root.clipboard_append(output_text.get("1.0", tk.END))

def clear_input():
    input_text.delete("1.0", tk.END)

def clear_output():
    output_text.config(state=tk.NORMAL)
    output_text.delete("1.0", tk.END)
    output_text.config(state=tk.DISABLED)

# ---------------- GUI Window ----------------
root = tk.Tk()
root.title("Caesar Cipher Encryption/Decryption Technique")
root.geometry("1000x600")
root.resizable(False, False)


root.rowconfigure(2, weight=1)
root.columnconfigure(0, weight=1)

# ---------------- Title ----------------
tk.Label(
    root,
    text="Caesar Cipher Encryption/Decryption Technique",
    font=("Arial", 14, "bold")
).grid(row=0, column=0, pady=20)

# ---------------- Top Controls ----------------
top_frame = tk.Frame(root)
top_frame.grid(row=1, column=0, pady=10)

tk.Label(top_frame, text="Shift Value:", font=("Arial", 11)).grid(row=0, column=0, padx=5)
shift_entry = tk.Entry(top_frame, width=10, fg="red")
shift_entry.grid(row=0, column=1, padx=5)

tk.Button(top_frame, text="Encrypt", width=15, command=encrypt_text)\
    .grid(row=0, column=2, padx=10)
tk.Button(top_frame, text="Decrypt", width=15, command=decrypt_text)\
    .grid(row=0, column=3, padx=10)

# ---------------- Main Area ----------------
main_frame = tk.Frame(root)
main_frame.grid(row=2, column=0, sticky="nsew", padx=10, pady=15)

main_frame.columnconfigure(0, weight=1)
main_frame.columnconfigure(1, weight=1)
main_frame.rowconfigure(1, weight=1)

# ================= LEFT PANEL =================
left_frame = tk.Frame(main_frame)
left_frame.grid(row=0, column=0, sticky="nsew", padx=5)
left_frame.columnconfigure(0, weight=1)
left_frame.rowconfigure(1, weight=1)

# Header row
left_header = tk.Frame(left_frame)
left_header.grid(row=0, column=0, sticky="ew")
left_header.columnconfigure(0, weight=1)

tk.Label(left_header, text="Enter Message:", font=("Arial", 11))\
    .grid(row=0, column=0, sticky="w")

tk.Button(left_header, text="Copy", width=8, command=copy_input)\
    .grid(row=0, column=1, padx=3)
tk.Button(left_header, text="Clear", width=8, command=clear_input)\
    .grid(row=0, column=2, padx=3)

# Text area
input_text = tk.Text(left_frame, borderwidth=2, relief="solid", fg="green", font=("Segoe UI", 10))
input_text.grid(row=1, column=0, sticky="nsew", pady=5)

# ================= RIGHT PANEL =================
right_frame = tk.Frame(main_frame)
right_frame.grid(row=0, column=1, sticky="nsew", padx=5)
right_frame.columnconfigure(0, weight=1)
right_frame.rowconfigure(1, weight=1)

# Header row
right_header = tk.Frame(right_frame)
right_header.grid(row=0, column=0, sticky="ew")
right_header.columnconfigure(0, weight=1)

tk.Label(right_header, text="Encrypted/Decrypted Message:", font=("Arial", 11))\
    .grid(row=0, column=0, sticky="w")

tk.Button(right_header, text="Copy", width=8, command=copy_output)\
    .grid(row=0, column=1, padx=3)
tk.Button(right_header, text="Clear", width=8, command=clear_output)\
    .grid(row=0, column=2, padx=3)

# Text area
output_text = tk.Text(right_frame, borderwidth=2, relief="solid", state=tk.DISABLED, fg="purple", font=("Segoe UI", 10))
output_text.grid(row=1, column=0, sticky="nsew", pady=5)

# ---------------- Run ----------------
root.mainloop()
