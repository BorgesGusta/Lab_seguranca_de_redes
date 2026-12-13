import socket

HOST = "127.0.0.1"
PORT = 8085

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:

    servidor.bind((HOST, PORT))
    servidor.listen(1)

    print(f"Servidor aguardando conexoes em {HOST}:{PORT}")

    conexao, endereco = servidor.accept()

    with conexao:
        print(f"Cliente conectado: {endereco}")

        dados = conexao.recv(1024)
        mensagem = dados.decode("utf-8")

        print(f"Mensagem recebida: {mensagem}")

        conexao.sendall("Mensagem recebida com sucesso!".encode("utf-8"))