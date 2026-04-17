import socket
from cryptography.fernet import Fernet

# 1. The same shared key as the server
KEY = b'u76_mY9V4G6X6b8v5Y9p8L2Z1qN0W3e4R5t6Y7u8I9o='
cipher = Fernet(KEY)

def start_client():
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect(('127.0.0.1', 5555))
    
    print("Connected to VPN Server via Secure Tunnel.")

    try:
        while True:
            message = input("Enter message to send over VPN (or 'quit'): ")
            if message.lower() == 'quit':
                break
            
            # Encrypt the message
            encrypted_message = cipher.encrypt(message.encode())
            print(f"Sending (Encrypted): {encrypted_message}")
            
            # Send through the socket
            client_socket.send(encrypted_message)
            
            # Receive and decrypt response
            encrypted_response = client_socket.recv(1024)
            decrypted_response = cipher.decrypt(encrypted_response).decode()
            print(f"Server Response: {decrypted_response}")
            
    finally:
        client_socket.close()

if __name__ == "__main__":
    start_client()