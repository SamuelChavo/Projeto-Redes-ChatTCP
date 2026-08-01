Projeto Chat TCP

Tecnologias
- Python
- Socket
- Threading

Funcionamento

Cliente
        │
        ▼
Servidor TCP
        │
        ▼
Broadcast
        │
        ▼
Demais clientes

Conceitos utilizados

✔ TCP
✔ Socket
✔ IPv4
✔ Threads
✔ Cliente-Servidor
✔ Broadcast
✔ Endereçamento IP
✔ Portas

Versão 2 — Melhorias implementadas

Comunicação entre computadores diferentes na mesma rede local.
Suporte a múltiplos clientes simultaneamente.
Identificação dos usuários pelo nome.
Lista de usuários online com /usuarios.
Mensagens privadas com /privado.
Comando /ajuda para visualizar os comandos disponíveis.
Comando /sair para encerrar a conexão corretamente.
Tratamento de desconexões de clientes.
Bloqueio de nomes de usuário repetidos.
Melhorias no gerenciamento das mensagens pelo servidor.
Correção da identificação do usuário antes do início das threads.