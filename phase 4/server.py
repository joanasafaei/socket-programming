"""
Chat Server with duplicate username prevention
"""

import socket
import threading
from datetime import datetime

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((socket.gethostbyname(socket.gethostname()), 12345))
server_socket.listen()

clients = dict()          # {socket: (username, color)}
username_to_socket = dict()  # {username: socket}


def get_connected_clients():
    """Return formatted string of connected clients (English)"""
    return "\n".join([f"{name} (Color: {color})" for _, (name, color) in clients.items()])


def broadcast(message):
    for client in list(clients.keys()):
        try:
            client.send(message)
        except:
            if client in clients:
                clients.pop(client)


def broadcast_except(sender_socket, message):
    for client in list(clients.keys()):
        if client != sender_socket:
            try:
                client.send(message)
            except:
                if client in clients:
                    clients.pop(client)


def receive_message(client_socket):
    address = str(client_socket)[-26:-3]
    while True:
        try:
            message = client_socket.recv(1024).decode("utf-8")

            # Private message handling
            if message.startswith("/pm "):
                parts = message.split(" ", 2)
                if len(parts) == 3:
                    target_username, pm_content = parts[1], parts[2]
                    sender_name, _ = clients[client_socket]

                    if target_username in username_to_socket:
                        target_socket = username_to_socket[target_username]
                        target_socket.send(f"[PM from {sender_name}] {pm_content}".encode("utf-8"))
                        client_socket.send(f"[You to {target_username}]: {pm_content}".encode("utf-8"))
                    else:
                        client_socket.send(f"User '{target_username}' not found.".encode("utf-8"))
                continue

            if message.lower() == "/exit":
                raise Exception

            client_name, client_color = clients[client_socket]
            formatted_message = f"{client_name}|{client_color}|{message}"
            broadcast(formatted_message.encode("utf-8"))

        except:
            if client_socket in clients:
                client_name, client_color = clients[client_socket]
                clients.pop(client_socket)
                if client_name.lower() in username_to_socket:
                    username_to_socket.pop(client_name.lower())
                client_socket.close()
                broadcast(f"{client_name}|{client_color}|has left the chat.".encode("utf-8"))

                # English console output
                print(f"{client_name} ({address}) has left the chat.")
                print("*" * 30)
                print(get_connected_clients())
                print("*" * 30)
            break


def connect_client():
    while True:
        client_socket, client_address = server_socket.accept()

        # English console output
        print(f"{client_address} connected.")
        print("*" * 30)

        try:
            client_info = client_socket.recv(1024).decode('utf-8').split('|')
            client_name = client_info[0]
            client_color = client_info[1] if len(client_info) > 1 else "black"

            check_name = client_name.lower()


            # Check for duplicate username
            if check_name in username_to_socket:

                error_msg = "ERROR|Username already taken. Please choose a different name."
                client_socket.send(error_msg.encode('utf-8'))
                client_socket.close()
                # English console output
                print(f"Connection rejected: username '{client_name}' is already taken.")
                print("*" * 30)
                continue

            valid_colors = ("black", "red", "green", "blue")
            if client_color not in valid_colors:
                client_color = "black"

            clients[client_socket] = (client_name, client_color)
            username_to_socket[check_name] = client_socket


            # English console output
            print(f"Client: {client_name} {str(client_socket)[-27:-1]} with color {client_color}")
            print("*" * 30)

            client_socket.send(f"welcome {client_name}\n".encode('utf-8'))
            broadcast(f"{client_name}|{client_color}|has joined the chat.".encode("utf-8"))

        except Exception as e:
            # English console output
            print(f"({str(client_socket)[-25:-2]}) connection failed.")
            print("*" * 30)
            print(get_connected_clients())
            print("*" * 30)
            client_socket.close()
            continue

        receive_thread = threading.Thread(target=receive_message, args=(client_socket,))
        receive_thread.start()


# Start server
print()
print("*" * 30)
print("Server is waiting for client connections...")
print("*" * 30)

connect_client()