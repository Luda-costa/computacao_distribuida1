# Projeto: Servidor de Mensagens Assíncrono (TCP)

Este projeto implementa um sistema simples de armazenamento e recuperação de mensagens utilizando o protocolo TCP e a biblioteca `asyncio` do Python.

## Como Executar

### 1. Iniciar o Servidor
Rode o arquivo servidor.py para inicializar o servidor
```bash
python servidor.py
```

### 2. Rode o cliente
Execute o arquivo cliente.py para enviar uma mensagem ao servidor

*obs: caso queira receber uma resposta va até o codigo cliente.py e mude a variavel operacao,
que está dentro da função para 0x01*
```bash
python cliente.py
