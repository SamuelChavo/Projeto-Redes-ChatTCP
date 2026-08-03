import socket
import threading

# IP do computador que está rodando o servidor
HOST = "163.176.130.15"
PORT = 5555

# Cria o socket TCP
cliente = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Conecta ao servidor
cliente.connect((HOST, PORT))


# ==================================================
# IDENTIFICAÇÃO DO USUÁRIO
# ==================================================

# Primeiro esperamos o servidor pedir o nome.
# Isso acontece ANTES das threads começarem.
mensagem = cliente.recv(1024).decode("utf-8")

if mensagem == "NOME":
    nome = input("Digite seu nome: ")
    cliente.send(nome.encode("utf-8"))


# ==================================================
# RECEBER MENSAGENS
# ==================================================

def receber():

    while True:

        try:
            mensagem = cliente.recv(1024).decode("utf-8")

            if mensagem.startswith("ERRO:"):
                print(mensagem)
                cliente.close()
                break

            else:
                print(mensagem)

        except:
            print("Você foi desconectado do servidor.")
            cliente.close()
            break


# ==================================================
# ENVIAR MENSAGENS
# ==================================================

def escrever():

    while True:

        try:

            mensagem = input("")

            cliente.send(
                mensagem.encode("utf-8")
            )

            if mensagem == "/sair":
                cliente.close()
                break

        except:
            break


# ==================================================
# THREADS
# ==================================================

thread_receber = threading.Thread(
    target=receber
)

thread_escrever = threading.Thread(
    target=escrever
)

thread_receber.start()
thread_escrever.start()