# TCP Socket Programming Assignment (with Encryption)

## 📌 Project Overview
This project implements a **TCP Client-Server application** in Python that:
- Accepts client requests (e.g., `SetA-Two`).
- Looks up values in pre-defined sets.
- Responds with server time repeated `n` times (where `n` = set value - 1 second).
- Handles multiple clients simultaneously.
- Uses **AES-based symmetric encryption (Fernet)** for all communication.

---

## 📂 Project Structure
TCP-Assignment/
├── client.py # Client program
├── server.py # Server program
├── generate_key.py # Script to generate secret.key
├── secret.key # Shared symmetric encryption key
├── requirements.txt # Dependencies
└── README.md # Documentation

---

## ⚙️ Setup Instructions

1. **Clone or extract project folder**.

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt

Generate encryption key (only if secret.key is missing):
python generate_key.py

Run the server:
python server.py

Run the client:
python client.py

## 🖥️ Usage Example

Client input:

Enter message (format SetX-Key, or 'quit' to exit): SetA-Two

Server response (client receives decrypted):

[SERVER] Server time: 2025-08-29 14:22:11
[SERVER] Server time: 2025-08-29 14:22:12


If not found:

[SERVER] EMPTY


Quit:

Enter message: quit
[SERVER] GOODBYE

🔒 Encryption

Both client → server and server → client messages are encrypted with Fernet symmetric encryption.
The secret.key file must exist on both sides.

✅ Features

Multi-client support

Secure encrypted communication

Clean exit handling

Fully matches assignment requirements (Part A + Part B)


👩‍💻 Author

Prepared for TCP Socket Programming Assignment.