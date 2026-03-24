import asyncio
import struct

async def enviar_mensagem(mensagem):
    # Conectando com o servidor
    destinatario, emissario = await asyncio.open_connection("127.0.0.1", 8888)

    # Enviando Dados
    informacao = mensagem.encode("utf-8")
    operacao = 0x01 # 0x00 Manda 0x01 recebe

    header_envio = struct.pack("!HB", len(informacao), operacao)
    emissario.write(header_envio + informacao)
    await emissario.drain()

    if operacao == 0x00:
        print("mensagem enviada")

    # Recebendo dados
    if operacao == 0x01:
        print("Pedido enviado ao servidor...")
        try:
            # Lê o header de 3 bytes que o servidor manda
            header_resposta = await asyncio.wait_for(destinatario.readexactly(3), timeout= 5.0)
            tamanho_mensagem, _= struct.unpack("!HB", header_resposta)
            # le a mensagem
            conteudo = await destinatario.readexactly(tamanho_mensagem)
            print(f"Servidor respondeu: {conteudo.decode('utf-8')}")

        except (asyncio.IncompleteReadError, asyncio.TimeoutError):
            print("servidor não respondeu")

    # limpa as conexões
    emissario.close()
    await emissario.wait_closed()

asyncio.run(enviar_mensagem("oi"))