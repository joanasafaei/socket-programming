import socket
import threading
import time

#creating the client socket IPV4 (AF_INET) and TCP (SOCK_STREAM)
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

#connecting to the client with specified ip address (your computer ip) and port number
client_socket.connect((socket.gethostbyname(socket.gethostname()), 12345))


def get_username():
    """Get username from user and handle duplicate name error"""
    while True:
        # receive the request for username from server
        message = client_socket.recv(1024).decode("utf-8")
        if message == "username":
            print("Please enter your username: ", end="")
            name = input().strip()
            client_socket.send(name.encode("utf-8"))

            # wait for server response (either welcome or error)
            try:
                response = client_socket.recv(1024).decode("utf-8")
                if response.startswith("ERROR"):
                    print(response)  # show error message
                    # close current connection
                    client_socket.close()
                    time.sleep(0.5)
                    # create a new socket and connect again
                    new_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                    new_socket.connect((socket.gethostbyname(socket.gethostname()), 12345))
                    # update the global client_socket variable
                    return new_socket, True  # return new socket and continue flag
                else:
                    # welcome message received, proceed
                    print(response)  # prints welcome message
                    return client_socket, False  # no need to retry
            except:
                print("Connection lost. Exiting...")
                return None, False


def send_message(sock):
    """sending message to client"""
    while True:
        #getting the message and send it
        message = input("")
        if message == "/exit":
            sock.close()
            break
        sock.send(message.encode("utf-8"))


def receive_message(sock):
    """receiving message from client"""
    while True:
        #we need a try except so that our program doesn't crash
        try:
            # receiving information from the client (buffer size is 1024)
            message = sock.recv(1024).decode("utf-8")
            print(message)
        #if there was an error
        except:
            print("disconnected!", end="")
            sock.close()
            break


# Main logic
while True:
    new_sock, retry = get_username()
    if retry:
        client_socket = new_sock
        continue  # ask for username again
    elif new_sock is None:
        break  # exit
    else:
        # starting the send and receiving functions with the connected socket
        receive_thread = threading.Thread(target=receive_message, args=(client_socket,))
        send_thread = threading.Thread(target=send_message, args=(client_socket,))
        receive_thread.start()
        send_thread.start()
        # wait for threads to finish (optional)
        receive_thread.join()
        send_thread.join()
        break