import socket
import threading

#creating the client socket IPV4 (AF_INET) and TCP (SOCK_STREAM)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#bind the sever to your computer ip and a desired port
server_socket.bind((socket.gethostbyname(socket.gethostname()), 12345))

# put it on listen (for incoming connection)
server_socket.listen()

#a dictionary for clients {socket: username}
clients = dict()

# NEW: dictionary to map username to socket (for duplicate check)
username_to_socket = dict()


def broadcast(message):
    """show the messages for everyone"""
    for client in clients.keys():
        client.send(message)


def receive_message(client_socket):
    """receive message from client"""

    while True:
        address = str(client_socket)[-26:-3]
        # we need a try except so that our program doesn't crash
        try:
            #receive the message from the client
            message = client_socket.recv(1024).decode("utf-8")
            if message.lower() == "/exit":
                raise Exception
            message = f"\033[1;34m\n\t{clients[client_socket]} ({address}): {message}\n\033[0m".encode("utf-8")
            #show the message to everyone
            broadcast(message)
        except:
            #name of client
            name = clients[client_socket]
            #remove the client from the dictionary
            clients.pop(client_socket)
            # NEW: remove username from mapping
            if name in username_to_socket:
                username_to_socket.pop(name)
            #close the connection for the client
            client_socket.close()
            #let others know that the client left the client
            broadcast(f"\033[1;31m\n\t{name} ({address}) has left the client!\n\033[0m".encode("utf-8"))
            print(f"{name} ({address}) has left the client.")
            print("*" * 30)
            break


def connect_client():
    """connecting to client"""
    while True:

        #accept incoming connections
        client_socket, client_address = server_socket.accept()
        print(f"{client_address} has connected.")
        print("*" * 30)

        try:
            #request for client name
            client_socket.send(f"username".encode('utf-8'))
            client_name = client_socket.recv(1024).decode('utf-8').lower()


            #  check for duplicate username
            if client_name in username_to_socket:
                # send error message and close connection
                error_msg = "ERROR: Username already taken. Please choose a different name."
                client_socket.send(error_msg.encode('utf-8'))
                client_socket.close()
                print(f"Connection rejected: username '{client_name}' is already taken.")
                print("*" * 30)
                continue  # go back to accept next client

            #adding the client to dictionary
            if len(client_name) != 0:
                clients.update({client_socket: client_name})
                # NEW: add to username mapping
                username_to_socket[client_name] = client_socket
                print(f"client: {clients[client_socket]} {str(client_socket)[-27:-1]}")
                print("*" * 30)

                #informing the client
                client_socket.send(f"\nwelcome {clients[client_socket]}, you are connected to the client.\n".encode('utf-8'))
                broadcast(f"\033[1;92m\n{clients[client_socket]} has joined the client.\n\033[0m".encode("utf-8"))
            else:
                raise Exception

        except:
            print(f"({str(client_socket)[-25:-2]}) has left the client.")
            print("*" * 30)
            continue

        #when a client connects to the client start a thread
        receive_thread = threading.Thread(target=receive_message, args=(client_socket,))
        receive_thread.start()


#set up the client
print()
print("*" * 30)
print("Server is looking for connections...")
print("*" * 30)
connect_client()