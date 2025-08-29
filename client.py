import socket
from cryptography.fernet import Fernet

HOST = "127.0.0.1"
PORT = 5555

# ----- Load encryption key -----
with open("secret.key", "rb") as f:
    SECRET_KEY = f.read()
cipher = Fernet(SECRET_KEY)


def send_encrypted(f, message: str):
    """Encrypt and send one message with newline."""
    f.write(cipher.encrypt(message.encode()) + b"\n")


def recv_decrypted(f):
    """Read one line and decrypt it (returns None on error/EOF)."""
    line = f.readline()
    if not line:
        return None
    try:
        return cipher.decrypt(line.strip()).decode()
    except Exception:
        return None


def start_client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        client.connect((HOST, PORT))
        f = client.makefile("rwb", buffering=0)

        while True:
            msg = input("Enter message (format SetX-Key, or 'quit' to exit): ").strip()
            send_encrypted(f, msg)

            if msg.lower() == "quit":
                response = recv_decrypted(f)
                if response:
                    print(f"[SERVER] {response}")
                break

            # Read until END
            while True:
                response = recv_decrypted(f)
                if response is None:
                    print("[SERVER CLOSED]")
                    return
                if response == "END":
                    break
                print(f"[SERVER] {response}")


if __name__ == "__main__":
    start_client()
