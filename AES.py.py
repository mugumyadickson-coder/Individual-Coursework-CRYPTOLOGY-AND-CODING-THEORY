import secrets
import string
import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

from Crypto.Cipher import AES
import base64


# AES ENCRYPTION FUNCTION
def encrypt_message():

    plaintext = plaintext_entry.get("1.0", tk.END).strip()
    secret_key = key_entry.get()

    if not plaintext or not secret_key:
        messagebox.showerror(
            "Input Error",
            "Please enter both plaintext and secret key."
        )
        return

    try:
        key = secret_key.encode("utf-8")

        if len(key) not in [16, 24, 32]:
            messagebox.showerror(
                "Invalid Key",
                "Your key must contain exactly 16, 24 or 32 bytes."
            )
            return

        # Create AES cipher
        cipher = AES.new(key, AES.MODE_GCM)

        # Encrypt plaintext
        ciphertext, tag = cipher.encrypt_and_digest(
            plaintext.encode("utf-8")
        )

        # Combine nonce, tag and ciphertext
        encrypted_data = cipher.nonce + tag + ciphertext

        # Convert to Base64
        encrypted_text = base64.b64encode(
            encrypted_data
        ).decode("utf-8")

        # Display ciphertext
        ciphertext_output.delete("1.0", tk.END)
        ciphertext_output.insert(tk.END, encrypted_text)

        decrypted_output.delete("1.0", tk.END)

        status_label.config(
            text="Encryption successful!",
            fg="#22c55e"
        )

    except Exception as error:

        messagebox.showerror(
            "Encryption Error",
            str(error)
        )


# AES DECRYPTION FUNCTION

def decrypt_message():

    encrypted_text = ciphertext_output.get(
        "1.0", tk.END
    ).strip()

    secret_key = key_entry.get()

    if not encrypted_text or not secret_key:
        messagebox.showerror(
            "Input Error",
            "Please enter ciphertext and secret key."
        )
        return

    try:
        key = secret_key.encode("utf-8")

        if len(key) not in [16, 24, 32]:
            raise ValueError(
                "Key must contain 16, 24 or 32 bytes."
            )

        # Decode Base64
        encrypted_data = base64.b64decode(
            encrypted_text,
            validate=True
        )

        if len(encrypted_data) < 32:
            raise ValueError("Invalid ciphertext.")

        # Extract encrypted components
        nonce = encrypted_data[:16]
        tag = encrypted_data[16:32]
        ciphertext = encrypted_data[32:]

        # Create AES cipher
        cipher = AES.new(
            key,
            AES.MODE_GCM,
            nonce=nonce
        )

        # Decrypt and verify
        decrypted_message = cipher.decrypt_and_verify(
            ciphertext,
            tag
        )

        # Convert bytes to text
        decrypted_text = decrypted_message.decode("utf-8")

        # Display original message
        decrypted_output.delete("1.0", tk.END)
        decrypted_output.insert(tk.END, decrypted_text)

        status_label.config(
            text="Decryption successful! Message verified.",
            fg="#22c55e"
        )

    except Exception:

        decrypted_output.delete("1.0", tk.END)

        status_label.config(
            text="Decryption failed!",
            fg="#ef4444"
        )

        messagebox.showerror(
            "Decryption Failed",
            "Incorrect key or modified/invalid ciphertext."
        )


# GENERATE RANDOM SECRET KEY

def generate_random_key():

    # "128-bit" -> 128 -> 16 characters (1 ASCII character = 1 byte)
    bits = int(key_size_var.get().split("-")[0])
    length = bits // 8

    # secrets uses the operating system's secure random generator
    alphabet = (
        string.ascii_letters
        + string.digits
        + string.punctuation
    )

    new_key = "".join(
        secrets.choice(alphabet) for _ in range(length)
    )

    key_entry.delete(0, tk.END)
    key_entry.insert(0, new_key)

    status_label.config(
        text=f"Random {bits}-bit key generated. "
             "Copy it - you need it to decrypt.",
        fg="#22c55e"
    )


# SHOW / HIDE SECRET KEY

def toggle_key():

    if key_entry.cget("show") == "*":

        key_entry.config(show="")

        show_key_button.config(text="Hide Key")

    else:

        key_entry.config(show="*")

        show_key_button.config(text="Show Key")


# COPY SECRET KEY

def copy_key():

    secret_key = key_entry.get()

    if not secret_key:

        messagebox.showwarning(
            "Warning",
            "There is no key to copy."
        )

        return

    root.clipboard_clear()
    root.clipboard_append(secret_key)

    status_label.config(
        text="Secret key copied successfully!",
        fg="#22c55e"
    )


# CLEAR ALL FIELDS

def clear_all():

    plaintext_entry.delete("1.0", tk.END)

    key_entry.delete(0, tk.END)

    ciphertext_output.delete("1.0", tk.END)

    decrypted_output.delete("1.0", tk.END)

    status_label.config(
        text="Ready for a new operation.",
        fg="#94a3b8"
    )


# MAIN APPLICATION WINDOW

root = tk.Tk()

root.title("AES Secure Encryption System")

root.geometry("850x780")

root.resizable(True, True)

root.minsize(760, 680)

root.configure(bg="#0f172a")


# HEADER

header = tk.Frame(
    root,
    bg="#1e293b",
    height=110
)

header.pack(fill="x")

title = tk.Label(
    header,
    text="AES ENCRYPTION SYSTEM",
    font=("Arial", 23, "bold"),
    bg="#1e293b",
    fg="white"
)

title.pack(pady=(20, 5))

subtitle = tk.Label(
    header,
    text="Advanced Encryption Standard | AES-256-GCM",
    font=("Arial", 11),
    bg="#1e293b",
    fg="#94a3b8"
)

subtitle.pack()


# MAIN CONTENT

main_frame = tk.Frame(
    root,
    bg="#0f172a"
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=35,
    pady=15
)


# PLAINTEXT INPUT

plaintext_label = tk.Label(
    main_frame,
    text="PLAINTEXT MESSAGE",
    font=("Arial", 11, "bold"),
    bg="#0f172a",
    fg="white"
)

plaintext_label.pack(anchor="w")

plaintext_entry = tk.Text(
    main_frame,
    height=3,
    font=("Arial", 11),
    bg="#1e293b",
    fg="white",
    insertbackground="white",
    relief="flat",
    padx=10,
    pady=10
)

plaintext_entry.pack(fill="both", expand=True, pady=8)


# SECRET KEY INPUT

key_label = tk.Label(
    main_frame,
    text="SECRET KEY (16, 24 OR 32 BYTES)",
    font=("Arial", 11, "bold"),
    bg="#0f172a",
    fg="white"
)

key_label.pack(anchor="w", pady=(10, 5))

key_frame = tk.Frame(
    main_frame,
    bg="#0f172a"
)

key_frame.pack(fill="x")

key_entry = tk.Entry(
    key_frame,
    font=("Arial", 11),
    show="*",
    bg="#1e293b",
    fg="white",
    insertbackground="white",
    relief="flat"
)

key_entry.pack(
    side="left",
    fill="x",
    expand=True,
    ipady=10,
    padx=(0, 10)
)

show_key_button = tk.Button(
    key_frame,
    text="Show Key",
    command=toggle_key,
    bg="#475569",
    fg="white",
    relief="flat",
    padx=15
)

show_key_button.pack(side="right")

copy_key_button = tk.Button(
    key_frame,
    text="Copy Key",
    command=copy_key,
    bg="#475569",
    fg="white",
    relief="flat",
    cursor="hand2",
    padx=15
)

copy_key_button.pack(side="right", padx=(0, 10))

generate_key_button = tk.Button(
    key_frame,
    text="Generate Key",
    command=generate_random_key,
    bg="#7c3aed",
    fg="white",
    activebackground="#6d28d9",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=15
)

generate_key_button.pack(side="right", padx=(0, 10))

key_size_var = tk.StringVar(value="256-bit")

key_size_menu = ttk.Combobox(
    key_frame,
    textvariable=key_size_var,
    values=("128-bit", "192-bit", "256-bit"),
    state="readonly",
    width=8
)

key_size_menu.pack(side="right", padx=(0, 10))


# ENCRYPTION BUTTON

encrypt_button = tk.Button(
    main_frame,
    text="Encrypt  \u25BC",
    command=encrypt_message,
    font=("Arial", 10, "bold"),
    bg="#16a34a",
    fg="white",
    activebackground="#15803d",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=22,
    pady=5
)

encrypt_button.pack(pady=(15, 10))


# CIPHERTEXT OUTPUT

ciphertext_label = tk.Label(
    main_frame,
    text="ENCRYPTED CIPHERTEXT",
    font=("Arial", 11, "bold"),
    bg="#0f172a",
    fg="white"
)

ciphertext_label.pack(anchor="w")

ciphertext_output = tk.Text(
    main_frame,
    height=4,
    font=("Consolas", 10),
    bg="#1e293b",
    fg="#38bdf8",
    insertbackground="white",
    relief="flat",
    padx=10,
    pady=10
)

ciphertext_output.pack(fill="both", expand=True, pady=8)


# DECRYPTION BUTTON

decrypt_button = tk.Button(
    main_frame,
    text="Decrypt  \u25BC",
    command=decrypt_message,
    font=("Arial", 10, "bold"),
    bg="#2563eb",
    fg="white",
    activebackground="#1d4ed8",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=22,
    pady=5
)

decrypt_button.pack(pady=(5, 10))

# DECRYPTED MESSAGE OUTPUT

decrypted_label = tk.Label(
    main_frame,
    text="DECRYPTED ORIGINAL MESSAGE",
    font=("Arial", 11, "bold"),
    bg="#0f172a",
    fg="white"
)

decrypted_label.pack(
    anchor="w",
    pady=(15, 5)
)

decrypted_output = tk.Text(
    main_frame,
    height=3,
    font=("Arial", 11),
    bg="#1e293b",
    fg="#22c55e",
    insertbackground="white",
    relief="flat",
    padx=10,
    pady=10
)

decrypted_output.pack(fill="both", expand=True, pady=5)


# ==========================================
# BOTTOM BAR: STATUS + CLEAR BUTTON
# ==========================================

bottom_frame = tk.Frame(
    main_frame,
    bg="#0f172a"
)

bottom_frame.pack(fill="x", pady=(10, 0))

status_label = tk.Label(
    bottom_frame,
    text="Ready for a new operation.",
    font=("Arial", 10),
    bg="#0f172a",
    fg="#94a3b8"
)

status_label.pack(side="left")

clear_button = tk.Button(
    bottom_frame,
    text="Clear All",
    command=clear_all,
    font=("Arial", 10, "bold"),
    bg="#dc2626",
    fg="white",
    activebackground="#b91c1c",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    padx=18,
    pady=5
)

clear_button.pack(side="right")


# ==========================================
# FOOTER
# ==========================================

footer = tk.Label(
    root,
    text="AES-256-GCM | Secure Data Encryption and Decryption",
    font=("Arial", 9),
    bg="#1e293b",
    fg="#94a3b8",
    pady=12
)

footer.pack(fill="x")


root.mainloop()