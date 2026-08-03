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


## Versão 2 — Melhorias implementadas

### Comunicação
- ✅ Comunicação entre computadores diferentes na mesma rede local.
- ✅ Suporte a múltiplos clientes simultaneamente.

### Usuários
- ✅ Identificação dos usuários por nome.
- ✅ Bloqueio de nomes de usuário repetidos.
- ✅ Lista de usuários online (`/usuarios`).

### Mensagens
- ✅ Mensagens públicas.
- ✅ Mensagens privadas (`/privado`).
- ✅ Exibição do horário em todas as mensagens.

### Comandos
- ✅ `/ajuda`
- ✅ `/usuarios`
- ✅ `/privado`
- ✅ `/sair`

### Estabilidade
- ✅ Tratamento de desconexões.
- ✅ Correção da identificação do usuário antes do início das threads.
- ✅ Melhor gerenciamento das mensagens pelo servidor.

## Versão 3 — Melhorias implementadas

### Comunicação
- ✅ Comunicação entre computadores diferentes pela Internet (VPS).
- ✅ Servidor hospedado em nuvem, permitindo conexões de redes distintas.

### Mensagens
- ✅ Exibição do horário em todas as mensagens.
- ✅ Histórico automático das mensagens em arquivo (`historico_chat.txt`).

### Usuários
- ✅ Exibição automática da quantidade de usuários online.
- ✅ Melhor gerenciamento das conexões e desconexões dos usuários.

### Monitoramento
- ✅ Registro (logs) das principais ações no servidor.
- ✅ Monitoramento de conexões, desconexões e envio de mensagens.

### Estrutura
- ✅ Organização do código para facilitar futuras expansões.
- ⏳ Interface gráfica (planejada para uma versão futura).