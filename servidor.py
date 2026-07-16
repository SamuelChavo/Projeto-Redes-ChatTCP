import socket
import threading

HOST = "127.0.0.1"  # Endereço local
PORT = 5555         # Porta do servidor

clientes = []
nomes = []

# Envia uma mensagem para todos os clientes
def broadcast(mensagem):
    for cliente in clientes:
        try:
            cliente.send(mensagem)
        except:
            cliente.close()
            if cliente in clientes:
                indice = clientes.index(cliente)
                clientes.remove(cliente)
                nomes.pop(indice)

# Trata cada cliente conectado
def tratar_cliente(cliente):
    while True:
        try:
            mensagem = cliente.recv(1024)
            broadcast(mensagem)

        except:
            indice = clientes.index(cliente)

            clientes.remove(cliente)
            cliente.close()

            nome = nomes.pop(indice)

            broadcast(f"{nome} saiu do chat.".encode("utf-8"))

            print(f"{nome} desconectou.")

            break

# Aceita novas conexões
def receber():
    while True:

        cliente, endereco = servidor.accept()

        print(f"Nova conexão: {str(endereco)}")

        cliente.send("NOME".encode("utf-8"))

        nome = cliente.recv(1024).decode("utf-8")

        nomes.append(nome)
        clientes.append(cliente)

        print(f"{nome} entrou no chat.")

        broadcast(f"{nome} entrou no chat.".encode("utf-8"))

        cliente.send("Conectado ao servidor!\n".encode("utf-8"))

        thread = threading.Thread(target=tratar_cliente, args=(cliente,))
        thread.start()

# Configuração do servidor
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

servidor.bind((HOST, PORT))

servidor.listen()

print("===================================")
print("Servidor iniciado com sucesso!")
print(f"IP: {HOST}")
print(f"Porta: {PORT}")
print("Aguardando conexões...")
print("===================================")

receber()