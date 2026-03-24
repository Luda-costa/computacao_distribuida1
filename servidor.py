import asyncio
import struct

mensagens = {}

async def receber_mensagem(destinatario, emissario):
    try:
        while True:

            try:
                # Le o header que o cliente manda
                header = await destinatario.readexactly(3)
            except asyncio.IncompleteReadError:
                print("Cliente saiu...\n")
                break

            # Pega informações do header e do cliente
            tamanho_mensagem, operacao = struct.unpack("!HB", header)
            endereco = emissario.get_extra_info("peername")
            ip = endereco[0]


            if operacao == 0x00: # Recebe a mensagem
                # Le a mensagem
                conteudo = await destinatario.readexactly(tamanho_mensagem)
                texto = conteudo.decode("utf-8")
                # Cria um ip no dicionario caso não exista
                if ip not in mensagens:
                    mensagens[ip] = []
                mensagens[ip].append(texto)
                print(f"A mensagem \"{texto}\" foi enviada com sucesso!")
                print(f"Emissario: \n{ip}\n")

            elif operacao == 0x01: # Envia a mensagem

                # Só execute se existir alguma mensagem no dicionario
                if not len(mensagens) < 1 :

                    # Pega a mensagem
                    mensagem = mensagens.get(ip, "")
                    mensagem = mensagem[-1]

                    # Codifica e envia
                    resposta = mensagem.encode("utf-8")
                    header = struct.pack("!HB", len(resposta), 0x01)
                    emissario.write(header + resposta)
                    await emissario.drain()

                    print(f"A mensagem \"{mensagem}\" foi enviada com sucesso!")
                    print(f"Destinatario: \n{ip}\n")

                else:
                    print("Nenhuma mensagem foi mandada ainda...")

    finally:
        emissario.close()
        await emissario.wait_closed()


async def main():
    server = await asyncio.start_server(receber_mensagem, "0.0.0.0", 8888)
    async with server:
        await server.serve_forever()

asyncio.run(main())

