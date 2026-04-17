import socket
from cryptography.fernet import Fernet

# 1. Load the shared key (In a real scenario, this is exchanged securely)
# For this demo, we use a fixed key.
KEY = b'u76_mY9V4G6X6b8v5Y9p8L2Z1qN0W3e4R5t6Y7u8I9o='
cipher = Fernet(KEY)

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.bind(('127.0.0.1', 5555))
    server_socket.listen(1)
    
    print("VPN Server is running... Waiting for secure connection.")
    
    conn, addr = server_socket.accept()
    print(f"Secure tunnel established with: {addr}")

    while True:
        # Receive encrypted data
        encrypted_data = conn.recv(1024)
        if not encrypted_data:
            break
        
        # Decrypt the data
        decrypted_message = cipher.decrypt(encrypted_data).decode()
        print(f"Received (Decrypted): {decrypted_message}")
        
        # Send an encrypted acknowledgement
        response = f"Server received: {decrypted_message}"
        conn.send(cipher.encrypt(response.encode()))

    conn.close()

if __name__ == "__main__":
    start_server()