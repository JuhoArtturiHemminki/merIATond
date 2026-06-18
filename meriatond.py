import tkinter as tk
from tkinter import ttk

TOKENS = {
    "if": "00000001 (0x01)",
    "then": "00000010 (0x02)",
    "else": "00000011 (0x03)",
    "end": "00000100 (0x04)",
    "print": "00000101 (0x05)"
}

TOKEN_IF = 0x01
TOKEN_THEN = 0x02
TOKEN_ELSE = 0x03
TOKEN_END = 0x04
TOKEN_PRINT = 0x05
TOKEN_NUM = 0x0A

def process_code():
    text = input_area.get("1.0", tk.END).strip().lower()
    words = text.split()
    
    byte_stream = bytearray()
    visual_bits = []
    size_bytes = 0
    
    for word in words:
        if word in TOKENS:
            token_val = int(TOKENS[word].split()[0], 2)
            byte_stream.append(token_val)
            visual_bits.append(f"[{word.upper()}: {TOKENS[word].split()[0]}]")
            size_bytes += 1
        elif word.isdigit():
            val = int(word) & 0xFF
            byte_stream.append(TOKEN_NUM)
            byte_stream.append(val)
            visual_bits.append(f"[NUM: 00001010] [VAL: {val:08b}]")
            size_bytes += 2
        else:
            visual_bits.append(f"['{word}': TEXT]")
            size_bytes += len(word)
            
    bits_label.config(text="  ➔  ".join(visual_bits) if visual_bits else "Awaiting input...")
    size_label.config(text=f"Binary File Size on Disk: {size_bytes} Bytes")
    return byte_stream

def execute_binary():
    byte_stream = process_code()
    output_area.config(state=tk.NORMAL)
    output_area.delete("1.0", tk.END)
    
    if not byte_stream:
        output_area.config(state=tk.DISABLED)
        return
        
    i = 0
    condition_met = True
    
    while i < len(byte_stream):
        token = byte_stream[i]
        
        if token == TOKEN_IF:
            i += 1
            if i < len(byte_stream) and byte_stream[i] == TOKEN_NUM:
                i += 1
                val = byte_stream[i]
                condition_met = (val != 0)
        elif token == TOKEN_THEN:
            if not condition_met:
                while i < len(byte_stream) and byte_stream[i] != TOKEN_ELSE and byte_stream[i] != TOKEN_END:
                    i += 1
                i -= 1
        elif token == TOKEN_ELSE:
            if condition_met:
                while i < len(byte_stream) and byte_stream[i] != TOKEN_END:
                    i += 1
                i -= 1
        elif token == TOKEN_PRINT:
            i += 1
            if i < len(byte_stream) and byte_stream[i] == TOKEN_NUM:
                i += 1
                val = byte_stream[i]
                output_area.insert(tk.END, f"{val}\n")
        i += 1
        
    output_area.config(state=tk.DISABLED)

def trigger_update(event=None):
    process_code()

root = tk.Tk()
root.title("merIATond: Architecture Prototype")
root.geometry("750x550")
root.configure(bg="#f5f5f5")

title_label = tk.Label(root, text="merIATond Code Workspace", font=("Arial", 14, "bold"), bg="#f5f5f5", fg="#212121")
title_label.pack(pady=10)

input_area = tk.Text(root, height=5, width=70, font=("Courier New", 11), relief=tk.SOLID, bd=1)
input_area.pack(pady=5)
input_area.bind("<KeyRelease>", trigger_update)

btn_frame = tk.Frame(root, bg="#f5f5f5")
btn_frame.pack(pady=10)

run_button = tk.Button(btn_frame, text="RUN BINARY", font=("Arial", 10, "bold"), bg="#2e7d32", fg="white", padx=15, pady=5, command=execute_binary, relief=tk.RAISED, bd=2)
run_button.pack()

ttk.Separator(root, orient='horizontal').pack(fill='x', padx=30, pady=10)

bits_title = tk.Label(root, text="RAW BITSTREAM MATRIX (DISK STORAGE)", font=("Arial", 9, "bold"), fg="#388e3c", bg="#f5f5f5")
bits_title.pack()

bits_label = tk.Label(root, text="Awaiting input...", font=("Courier New", 9, "bold"), wraplength=680, justify="center", bg="#e8f5e9", fg="#1b5e20", pady=8, relief=tk.GROOVE)
bits_label.pack(pady=5, fill='x', padx=30)

size_label = tk.Label(root, text="Binary File Size on Disk: 0 Bytes", font=("Arial", 10, "italic"), bg="#f5f5f5", fg="#424242")
size_label.pack(pady=5)

output_title = tk.Label(root, text="SYSTEM OUTPUT (TERMINAL)", font=("Arial", 9, "bold"), fg="#424242", bg="#f5f5f5")
output_title.pack(pady=(10, 0))

output_area = tk.Text(root, height=5, width=70, font=("Courier New", 11), bg="#1e1e1e", fg="#ffffff", relief=tk.SOLID, bd=1, state=tk.DISABLED)
output_area.pack(pady=5)

footer_label = tk.Label(root, text="merIATond Engine v1.0.0 — Text UI Mode", font=("Arial", 8), fg="#9e9e9e", bg="#f5f5f5")
footer_label.pack(side=tk.BOTTOM, pady=10)

root.mainloop()
