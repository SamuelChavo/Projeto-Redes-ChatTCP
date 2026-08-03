import socket
import threading
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime

<<<<<<< HEAD
# ======================================================
# CORES 
# ======================================================
COR_HEADER = "#075E54"
COR_HEADER_TEXTO = "#FFFFFF"
COR_FUNDO_CHAT = "#ECE5DD"
COR_BOLHA_ENVIADA = "#DCF8C6"
COR_BOLHA_RECEBIDA = "#FFFFFF"
COR_BOLHA_PRIVADO = "#D9C7FF"
COR_SISTEMA = "#FFF3C4"
COR_SIDEBAR = "#FFFFFF"
COR_SIDEBAR_HEADER = "#128C7E"
COR_ENTRADA_BG = "#F0F0F0"
FONTE_PADRAO = ("Segoe UI", 10)
FONTE_NEGRITO = ("Segoe UI", 10, "bold")
=======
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
>>>>>>> 8601efb99bfdb8855a750062063aa28eaaa35622


class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Chat TCP")
        self.root.geometry("420x600")
        self.root.configure(bg=COR_FUNDO_CHAT)

        self.cliente = None
        self.nome = ""
        self.conectado = False

        self.montar_tela_login()

    # ==================================================
    # TELA DE LOGIN (host, porta, nome)
    # ==================================================
    def montar_tela_login(self):
        self.login_frame = tk.Frame(self.root, bg=COR_FUNDO_CHAT)
        self.login_frame.pack(expand=True, fill="both")

        tk.Label(
            self.login_frame, text="💬 Chat TCP", font=("Segoe UI", 20, "bold"),
            bg=COR_FUNDO_CHAT, fg=COR_HEADER
        ).pack(pady=(60, 30))

        campo_frame = tk.Frame(self.login_frame, bg=COR_FUNDO_CHAT)
        campo_frame.pack(pady=10)

        tk.Label(campo_frame, text="Endereço do servidor (IP)", font=FONTE_PADRAO,
                 bg=COR_FUNDO_CHAT).grid(row=0, column=0, sticky="w", pady=(0, 2))
        self.entry_host = tk.Entry(campo_frame, font=FONTE_PADRAO, width=28)
        self.entry_host.insert(0, "192.168.0.4")
        self.entry_host.grid(row=1, column=0, pady=(0, 12))

        tk.Label(campo_frame, text="Porta", font=FONTE_PADRAO,
                 bg=COR_FUNDO_CHAT).grid(row=2, column=0, sticky="w", pady=(0, 2))
        self.entry_porta = tk.Entry(campo_frame, font=FONTE_PADRAO, width=28)
        self.entry_porta.insert(0, "5555")
        self.entry_porta.grid(row=3, column=0, pady=(0, 12))

        tk.Label(campo_frame, text="Seu nome", font=FONTE_PADRAO,
                 bg=COR_FUNDO_CHAT).grid(row=4, column=0, sticky="w", pady=(0, 2))
        self.entry_nome = tk.Entry(campo_frame, font=FONTE_PADRAO, width=28)
        self.entry_nome.grid(row=5, column=0, pady=(0, 20))
        self.entry_nome.bind("<Return>", lambda e: self.conectar())

        btn_conectar = tk.Button(
            campo_frame, text="Conectar", font=FONTE_NEGRITO,
            bg=COR_HEADER, fg="white", relief="flat", padx=20, pady=8,
            command=self.conectar, cursor="hand2"
        )
        btn_conectar.grid(row=6, column=0, pady=10)

        self.label_status = tk.Label(
            self.login_frame, text="", font=FONTE_PADRAO, bg=COR_FUNDO_CHAT, fg="red"
        )
        self.label_status.pack(pady=10)

    def conectar(self):
        host = self.entry_host.get().strip()
        porta_txt = self.entry_porta.get().strip()
        nome = self.entry_nome.get().strip()

        if not host or not porta_txt or not nome:
            self.label_status.config(text="Preencha todos os campos.")
            return

        try:
            porta = int(porta_txt)
        except ValueError:
            self.label_status.config(text="Porta inválida.")
            return

        try:
            self.cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.cliente.connect((host, porta))

            # Handshake: servidor pede o nome
            pedido = self.cliente.recv(1024).decode("utf-8")
            if pedido == "NOME":
                self.cliente.send(nome.encode("utf-8"))

            # Resposta após envio do nome (boas-vindas ou erro de nome duplicado)
            resposta = self.cliente.recv(1024).decode("utf-8")
            if resposta.startswith("ERRO:"):
                self.cliente.close()
                self.label_status.config(text=resposta.replace("ERRO:", "").strip())
                return

        except Exception as e:
            self.label_status.config(text=f"Não foi possível conectar: {e}")
            return

        self.nome = nome
        self.conectado = True
        self.login_frame.destroy()
        self.montar_interface_chat()

        thread_receber = threading.Thread(target=self.receber, daemon=True)
        thread_receber.start()

        self.solicitar_usuarios()

    # ==================================================
    # INTERFACE PRINCIPAL DO CHAT
    # ==================================================
    def montar_interface_chat(self):
        # ---- Cabeçalho ----
        header = tk.Frame(self.root, bg=COR_HEADER, height=55)
        header.pack(side="top", fill="x")

        tk.Label(
            header, text=f"💬 Chat TCP", font=("Segoe UI", 13, "bold"),
            bg=COR_HEADER, fg=COR_HEADER_TEXTO
        ).pack(side="left", padx=15, pady=12)

        tk.Label(
            header, text=f"Logado como: {self.nome}", font=("Segoe UI", 9),
            bg=COR_HEADER, fg="#D9F2EA"
        ).pack(side="right", padx=15)

        # ---- Corpo: sidebar + chat ----
        corpo = tk.Frame(self.root, bg=COR_FUNDO_CHAT)
        corpo.pack(side="top", fill="both", expand=True)

        # Sidebar (usuários online)
        sidebar = tk.Frame(corpo, bg=COR_SIDEBAR, width=130)
        sidebar.pack(side="left", fill="y")

        tk.Label(
            sidebar, text="ONLINE", font=("Segoe UI", 9, "bold"),
            bg=COR_SIDEBAR_HEADER, fg="white"
        ).pack(fill="x", pady=(0, 2), ipady=6)

        self.lista_usuarios = tk.Listbox(
            sidebar, font=FONTE_PADRAO, bd=0, highlightthickness=0,
            activestyle="none", selectbackground="#DCF8C6"
        )
        self.lista_usuarios.pack(fill="both", expand=True)
        self.lista_usuarios.bind("<Double-Button-1>", self.selecionar_usuario_privado)

        dica = tk.Label(
            sidebar, text="2 cliques\npara msg\nprivada", font=("Segoe UI", 7),
            bg=COR_SIDEBAR, fg="gray"
        )
        dica.pack(pady=4)

        # Área de chat com rolagem
        chat_container = tk.Frame(corpo, bg=COR_FUNDO_CHAT)
        chat_container.pack(side="left", fill="both", expand=True)

        self.canvas = tk.Canvas(chat_container, bg=COR_FUNDO_CHAT, highlightthickness=0)
        scrollbar = ttk.Scrollbar(chat_container, orient="vertical", command=self.canvas.yview)
        self.scroll_frame = tk.Frame(self.canvas, bg=COR_FUNDO_CHAT)

        self.scroll_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.janela_canvas = self.canvas.create_window((0, 0), window=self.scroll_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)

        self.canvas.bind(
            "<Configure>",
            lambda e: self.canvas.itemconfig(self.janela_canvas, width=e.width)
        )
        self.canvas.bind_all("<MouseWheel>", self.rolar_mouse)

        self.canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # ---- Barra de entrada de texto ----
        entrada_frame = tk.Frame(self.root, bg=COR_ENTRADA_BG, height=55)
        entrada_frame.pack(side="bottom", fill="x")

        self.entry_msg = tk.Entry(entrada_frame, font=FONTE_PADRAO, relief="flat")
        self.entry_msg.pack(side="left", fill="x", expand=True, padx=(10, 5), pady=10, ipady=6)
        self.entry_msg.bind("<Return>", self.enviar)
        self.entry_msg.focus()

        btn_ajuda = tk.Button(
            entrada_frame, text="?", font=FONTE_NEGRITO, bg="#CFCFCF",
            relief="flat", width=3, command=self.mostrar_ajuda, cursor="hand2"
        )
        btn_ajuda.pack(side="left", padx=2)

        btn_enviar = tk.Button(
            entrada_frame, text="Enviar", font=FONTE_NEGRITO, bg=COR_HEADER,
            fg="white", relief="flat", padx=15, command=self.enviar, cursor="hand2"
        )
        btn_enviar.pack(side="left", padx=(2, 10))

        self.root.protocol("WM_DELETE_WINDOW", self.sair)

        self.adicionar_bolha("Conectado ao servidor!", "sistema")

    def rolar_mouse(self, evento):
        self.canvas.yview_scroll(int(-1 * (evento.delta / 120)), "units")

    def selecionar_usuario_privado(self, evento):
        selecao = self.lista_usuarios.curselection()
        if not selecao:
            return
        usuario = self.lista_usuarios.get(selecao[0])
        if usuario == self.nome:
            return
        self.entry_msg.delete(0, tk.END)
        self.entry_msg.insert(0, f"/privado {usuario} ")
        self.entry_msg.focus()
        self.entry_msg.icursor(tk.END)

    def mostrar_ajuda(self):
        if self.conectado:
            try:
                self.cliente.send("/ajuda".encode("utf-8"))
            except Exception:
                pass

    # ==================================================
    # ENVIO DE MENSAGENS
    # ==================================================
    def enviar(self, evento=None):
        mensagem = self.entry_msg.get().strip()
        if not mensagem or not self.conectado:
            return

        try:
            self.cliente.send(mensagem.encode("utf-8"))
        except Exception:
            self.adicionar_bolha("Falha ao enviar mensagem.", "sistema")
            return

        self.entry_msg.delete(0, tk.END)

        if mensagem == "/sair":
            self.conectado = False
            self.cliente.close()
            self.adicionar_bolha("Você saiu do chat.", "sistema")

    # ==================================================
    # RECEBIMENTO DE MENSAGENS (thread separada)
    # ==================================================
    def receber(self):
        while self.conectado:
            try:
                mensagem = self.cliente.recv(2048).decode("utf-8")
                if not mensagem:
                    break
                self.root.after(0, self.processar_mensagem, mensagem)
            except Exception:
                break

        self.conectado = False
        self.root.after(0, lambda: self.adicionar_bolha("Você foi desconectado do servidor.", "sistema"))

    def processar_mensagem(self, mensagem):
        texto = mensagem.strip("\n")

        # Lista de usuários online
        if "--- USUÁRIOS ONLINE ---" in mensagem:
            usuarios = [
                linha.strip("- ").strip()
                for linha in mensagem.splitlines()
                if linha.strip().startswith("-")
            ]
            self.atualizar_lista_usuarios(usuarios)
            return

        # Erro do servidor (ex: nome duplicado durante a sessão)
        if texto.startswith("ERRO:"):
            self.adicionar_bolha(texto.replace("ERRO:", "").strip(), "sistema")
            return

        # Lista de comandos (/ajuda)
        if "COMANDOS" in texto and texto.strip().startswith("---"):
            self.adicionar_bolha(texto, "sistema")
            return

        # Entrada/saída de usuários -> atualiza lista automaticamente
        if "entrou no chat." in texto or "saiu do chat." in texto:
            self.adicionar_bolha(self.limpar_horario(texto), "sistema")
            self.solicitar_usuarios()
            return

        # Mensagens privadas recebidas
        if "[PRIVADO]" in texto:
            self.adicionar_bolha(self.limpar_horario(texto), "privado_recebido")
            return

        # Confirmação de mensagem privada enviada por mim
        if "[PRIVADO para" in texto:
            self.adicionar_bolha(self.limpar_horario(texto), "privado_enviado")
            return

        # Mensagem normal de chat: "Nome: texto"
        if ": " in texto:
            nome_remetente, conteudo = texto.split(": ", 1)
            if nome_remetente == self.nome:
                self.adicionar_bolha(conteudo, "enviado")
            else:
                self.adicionar_bolha(conteudo, "recebido", remetente=nome_remetente)
            return

        # Qualquer outra mensagem (boas-vindas etc.)
        self.adicionar_bolha(texto, "sistema")

    @staticmethod
    def limpar_horario(texto):
        # Remove o prefixo [HH:MM] que o servidor já inclui, pois a bolha mostra o próprio horário
        if texto.startswith("[") and "]" in texto:
            return texto.split("]", 1)[1].strip()
        return texto

    # ==================================================
    # ATUALIZAÇÃO DA LISTA DE USUÁRIOS (sidebar)
    # ==================================================
    def atualizar_lista_usuarios(self, usuarios):
        self.lista_usuarios.delete(0, tk.END)
        for usuario in usuarios:
            if usuario == self.nome:
                self.lista_usuarios.insert(tk.END, f"{usuario} (você)")
            else:
                self.lista_usuarios.insert(tk.END, usuario)

    def solicitar_usuarios(self):
        if self.conectado:
            try:
                self.cliente.send("/usuarios".encode("utf-8"))
            except Exception:
                pass
            # Atualiza a lista periodicamente
            self.root.after(6000, self.solicitar_usuarios)

    # ==================================================
    # BOLHAS DE MENSAGEM (estilo WhatsApp)
    # ==================================================
    def adicionar_bolha(self, texto, tipo, remetente=None):
        agora = datetime.now().strftime("%H:%M")
        linha = tk.Frame(self.scroll_frame, bg=COR_FUNDO_CHAT)
        linha.pack(fill="x", pady=3, padx=8)

        if tipo == "sistema":
            bolha = tk.Frame(linha, bg=COR_SISTEMA)
            bolha.pack(anchor="center", pady=2)
            tk.Label(
                bolha, text=texto, font=("Segoe UI", 8, "italic"),
                bg=COR_SISTEMA, fg="#5C4A00", wraplength=280, justify="center"
            ).pack(padx=10, pady=4)
            return

        if tipo == "enviado":
            cor = COR_BOLHA_ENVIADA
            ancora = "e"
            cabecalho = None
        elif tipo == "recebido":
            cor = COR_BOLHA_RECEBIDA
            ancora = "w"
            cabecalho = remetente
        elif tipo == "privado_enviado":
            cor = COR_BOLHA_PRIVADO
            ancora = "e"
            cabecalho = "🔒 Privado"
        elif tipo == "privado_recebido":
            cor = COR_BOLHA_PRIVADO
            ancora = "w"
            cabecalho = "🔒 Privado"
        else:
            cor = COR_BOLHA_RECEBIDA
            ancora = "w"
            cabecalho = None

        bolha = tk.Frame(linha, bg=cor)
        bolha.pack(anchor=ancora, padx=4)

        conteudo = tk.Frame(bolha, bg=cor)
        conteudo.pack(padx=10, pady=6)

        if cabecalho:
            tk.Label(
                conteudo, text=cabecalho, font=("Segoe UI", 8, "bold"),
                bg=cor, fg=COR_HEADER, justify="left", anchor="w"
            ).pack(fill="x")

        tk.Label(
            conteudo, text=texto, font=FONTE_PADRAO, bg=cor,
            wraplength=260, justify="left", anchor="w"
        ).pack(fill="x")

        tk.Label(
            conteudo, text=agora, font=("Segoe UI", 7), bg=cor, fg="#555555"
        ).pack(anchor="e")

        self.root.after(50, self.rolar_para_baixo)

    def rolar_para_baixo(self):
        self.canvas.update_idletasks()
        self.canvas.yview_moveto(1.0)

    # ==================================================
    # SAIR DO CHAT
    # ==================================================
    def sair(self):
        if self.conectado:
            try:
                self.cliente.send("/sair".encode("utf-8"))
                self.cliente.close()
            except Exception:
                pass
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = ChatApp(root)
    root.mainloop()
