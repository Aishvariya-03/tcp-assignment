import socket
import threading
import time
from datetime import datetime, timedelta
from cryptography.fernet import Fernet

# ----- Predefined sets -----
DATA_SETS = {
    "SetA": {"One": 1, "Two": 2},
    "SetB": {"Three": 3, "Four": 4},
    "SetC": {"Five": 5, "Six": 6},
    "SetD": {"Seven": 7, "Eight": 8},
    "SetE": {"Nine": 9, "Ten": 10},
}

HOST = "127.0.0.1"
PORT = 5555

# ----- Load encryption key -----
with open("secret.key", "rb") as f:
    cipher = Fernet(f.read())


def process_message(msg: str):
    """Return list of timestamp strings (length n) or ['EMPTY']."""  
    try:
        set_name, key = msg.strip().split("-")
        n = DATA_SETS.get(set_name, {}).get(key)
        if not isinstance(n, int):
            return ["EMPTY"]
    except ValueError:
        return ["EMPTY"]

    now = datetime.now()
    return [(now + timedelta(seconds=i)).strftime("%d-%m-%Y %H:%M:%S") for i in range(n)]


def send_encrypted(f, message: str):
    """Encrypt and send one message with newline."""
    f.write(cipher.encrypt(message.encode()) + b"\n")


def handle_client(conn: socket.socket, addr):
    print(f"[NEW CONNECTION] {addr} connected.")
    f = conn.makefile("rwb", buffering=0)

    try:
        for line in f:
            try:
                msg = cipher.decrypt(line.strip()).decode()
            except Exception:
                print(f"[ERROR] Could not decrypt message from {addr}")
                break

            if msg.lower() == "quit":
                send_encrypted(f, "GOODBYE")
                break

            # Handle GET request
            if msg.upper().startswith("GET "):
                _, set_name = msg.split(maxsplit=1)
                subset = DATA_SETS.get(set_name)
                if subset:
                    for k, v in subset.items():
                        send_encrypted(f, f"{k}={v}")
                else:
                    send_encrypted(f, "EMPTY")
                send_encrypted(f, "END")
                continue

            # Handle normal SET-KEY request
            print(f"[RECEIVED] {msg} from {addr}")
            for item in process_message(msg):
                send_encrypted(f, item)
                time.sleep(1)
            send_encrypted(f, "END")

    except Exception as e:
        print(f"[ERROR] {addr}: {e}")
    finally:
        f.close()
        conn.close()
        print(f"[DISCONNECTED] {addr} disconnected.")


def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind((HOST, PORT))
        server.listen()
        print(f"[SERVER STARTED] Listening on {HOST}:{PORT}")

        while True:
            conn, addr = server.accept()
            threading.Thread(target=handle_client, args=(conn, addr), daemon=True).start()


if __name__ == "__main__":
    start_server()
