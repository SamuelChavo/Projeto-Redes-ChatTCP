import socket
import threading
from datetime import datetime

HOST = "0.0.0.0"
PORT = 5555

HISTORICO = "historico_chat.txt"

clientes = []
nomes = []

def horario():
    return datetime.now().strftime("%H:%M")


# Salva uma linha no arquivo de histórico
def salvar_historico(texto):
    with open(HISTORICO, "a", encoding="utf-8") as arquivo:
        arquivo.write(texto + "\n")


# Envia mensagem para todos os clientes
def broadcast(mensagem):
    salvar_historico(mensagem)

    for cliente in clientes:
        try:
            cliente.send(mensagem.encode("utf-8"))
        except:
            remover_cliente(cliente)


# Remove um cliente
def remover_cliente(cliente):
    if cliente in clientes:
        indice = clientes.index(cliente)

        nome = nomes[indice]

        clientes.remove(cliente)
        nomes.remove(nome)

        cliente.close()

        print(f"[LOG] {nome} desconectou.")

        broadcast(f"[{horario()}] {nome} saiu do chat.")
        broadcast(f"Usuários online: {len(nomes)}")


# Mostra os usuários online
def mostrar_usuarios(cliente):
    lista = "\n--- USUÁRIOS ONLINE ---\n"

    for nome in nomes:
        lista += f"- {nome}\n"

    cliente.send(lista.encode("utf-8"))


# Envia mensagem privada
def mensagem_privada(remetente, mensagem):
    partes = mensagem.split(" ", 2)

    if len(partes) < 3:
        remetente.send(
            "Use: /privado nome mensagem".encode("utf-8")
        )
        return

    nome_destino = partes[1]
    texto = partes[2]

    if nome_destino in nomes:
        indice_remetente = clientes.index(remetente)
        nome_remetente = nomes[indice_remetente]

        indice_destino = nomes.index(nome_destino)
        destino = clientes[indice_destino]

        destino.send(
            f"[{horario()}] [PRIVADO] {nome_remetente}: {texto}".encode("utf-8")
        )

        remetente.send(
            f"[{horario()}] [PRIVADO para {nome_destino}]: {texto}".encode("utf-8")
        )

        salvar_historico(
            f"[{horario()}] [PRIVADO] {nome_remetente} -> {nome_destino}: {texto}"
        )

        print(f"[LOG] Mensagem privada: {nome_remetente} -> {nome_destino}: {texto}")

    else:
        remetente.send(
            f"Usuário '{nome_destino}' não encontrado.".encode("utf-8")
        )


# Trata cada cliente conectado
def tratar_cliente(cliente):

    while True:

        try:
            mensagem = cliente.recv(1024).decode("utf-8")

            if not mensagem:
                remover_cliente(cliente)
                break

            # Lista de usuários
            if mensagem == "/usuarios":
                mostrar_usuarios(cliente)

            # Mensagem privada
            elif mensagem.startswith("/privado "):
                mensagem_privada(cliente, mensagem)

            # Ajuda
            elif mensagem == "/ajuda":

                ajuda = """
--- COMANDOS ---

/usuarios
Mostra usuários conectados.

/privado nome mensagem
Envia uma mensagem privada.

/ajuda
Mostra os comandos.

/sair
Sai do chat.
"""

                cliente.send(ajuda.encode("utf-8"))

            # Sair
            elif mensagem == "/sair":
                remover_cliente(cliente)
                break

            # Mensagem normal
            else:

                indice = clientes.index(cliente)
                nome = nomes[indice]

                print(f"[LOG] Mensagem de {nome}: {mensagem}")

                broadcast(f"{nome}: {mensagem}")

        except:
            remover_cliente(cliente)
            break


# Aceita novas conexões
def receber():

    while True:

        cliente, endereco = servidor.accept()

        print(f"[LOG] Nova conexão: {endereco}")

        cliente.send("NOME".encode("utf-8"))

        nome = cliente.recv(1024).decode("utf-8")

        # Evita nomes repetidos
        if nome in nomes:

            cliente.send(
                "ERRO: Esse nome já está sendo utilizado.".encode("utf-8")
            )

            cliente.close()

            continue

        nomes.append(nome)
        clientes.append(cliente)

        print(f"[LOG] {nome} conectado.")

        broadcast(f"[{horario()}] {nome} entrou no chat.")
        broadcast(f"Usuários online: {len(nomes)}")

        cliente.send(
            "\nConectado ao servidor! Digite /ajuda para ver os comandos.\n"
            .encode("utf-8")
        )

        thread = threading.Thread(
            target=tratar_cliente,
            args=(cliente,)
        )

        thread.start()


# Criação do socket TCP
servidor = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

servidor.bind((HOST, PORT))

servidor.listen()

# Garante que o arquivo de histórico já exista ao iniciar o servidor
open(HISTORICO, "a", encoding="utf-8").close()

print("===================================")
print("Servidor iniciado com sucesso!")
print(f"Porta: {PORT}")
print("Aguardando conexões...")
print("===================================")

receber()