import socket

HOST = "127.0.0.1"
PORT = 8085

mensagem = input("Alice, digite sua mensagem: ")

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:

    cliente.connect((HOST, PORT))

    print("Conectado ao servidor Bob.")

    cliente.sendall(mensagem.encode("utf-8"))

    resposta = cliente.recv(1024)

    print(f"Resposta de Bob: {resposta.decode('utf-8')}")