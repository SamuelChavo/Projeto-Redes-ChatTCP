import socket
import threading

HOST = "127.0.0.1"   # Mesmo IP do servidor
PORT = 5555          # Mesma porta do servidor

# Conecta ao servidor
cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
cliente.connect((HOST, PORT))

# Recebe mensagens do servidor
def receber():
    while True:
        try:
            mensagem = cliente.recv(1024).decode("utf-8")

            if mensagem == "NOME":
                global nome
                nome = input("Digite seu nome: ")
                cliente.send(nome.encode("utf-8"))
            else:
                print(mensagem)

        except:
            print("Você foi desconectado do servidor.")
            cliente.close()
            break

# Envia mensagens para o servidor
def escrever():
    while True:
        mensagem = input("")
        mensagem = f"{nome}: {mensagem}"
        cliente.send(mensagem.encode("utf-8"))

# Thread para receber mensagens
thread_receber = threading.Thread(target=receber)
thread_receber.start()

# Thread para enviar mensagens
thread_escrever = threading.Thread(target=escrever)
thread_escrever.start()