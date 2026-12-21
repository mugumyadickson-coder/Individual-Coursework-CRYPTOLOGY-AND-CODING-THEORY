# Individual-Coursework-CRYPTOLOGY-AND-CODING-THEORY
Imprementation of  AES
# AES Encryption and Decryption System

## 1. Project Overview

This project is a Python-based application that demonstrates secure data encryption and decryption using the **Advanced Encryption Standard (AES)**.

It provides a graphical user interface (GUI) that allows users to enter a message, generate or enter a secret key, encrypt the message, and decrypt it back to its original form.

The application uses AES in **Galois/Counter Mode (GCM)** to provide confidentiality and authentication.

## 2. Features

- Encrypt messages using AES-GCM.
- Decrypt encrypted messages using the correct secret key.
- Supports AES-128, AES-192 and AES-256 key sizes.
- Generate secure random secret keys.
- Show or hide the secret key.
- Copy the secret key to the clipboard.
- Detect incorrect keys or modified ciphertext.
- Clear all input and output fields.
- User-friendly graphical interface built with Tkinter.

## 3. Technologies Used

- **Python** – Main programming language.
- **Tkinter** – Graphical user interface.
- **PyCryptodome** – AES encryption and decryption.
- **Base64** – Encoding encrypted data for display.
- **Secrets module** – Secure random key generation.

## 4. Requirements

- Python 3 installed.
- PyCryptodome library.

## 5. Installation

Clone this repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate into the project folder:

```bash
cd AES_Encryption_System
```

Install the required library:

```bash
py -m pip install pycryptodome
```

## 6. How to Run

Run the application using:

```bash
py main.py
```

## 7. How to Use the Application

1. Enter the original message in the plaintext field.
2. Select a key size: 128-bit, 192-bit or 256-bit.
3. Click **Generate Key** or enter a valid secret key.
4. Click **Encrypt** to encrypt the message.
5. The encrypted result will appear in the ciphertext field.
6. Click **Decrypt** using the same secret key.
7. The original message will appear in the decrypted message field.

**Important:** Keep the secret key safe. The same key is required to decrypt the message.

## 8. How AES-GCM Works in This Project

The application uses AES in GCM mode.

During encryption:
- A secret key is used to create the AES cipher.
- A nonce is generated for the encryption operation.
- The plaintext is encrypted.
- An authentication tag is generated.
- The nonce, authentication tag and ciphertext are combined and encoded using Base64.

During decryption:
- The Base64 data is decoded.
- The nonce, authentication tag and ciphertext are extracted.
- The same secret key and nonce are used.
- The message is decrypted and the authentication tag is verified.

## 9. Security Notes

- Use a securely generated random key.
- Never share your secret key with unauthorized people.
- The same key is required for decryption.
- Do not reuse a nonce with the same AES-GCM key.
- This project is an educational demonstration of AES encryption and decryption.

## 10. Author

**Dickson Mugumya**

Cryptology Individual Coursework

## 11. License

This project was developed for educational and academic purposes.
