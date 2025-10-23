import aio_pika, asyncio, json

RABBIT_URL = "amqp://guest:guest@localhost/"

async def consume_investments():
    connection = await aio_pika.connect_robust(RABBIT_URL)
    async with connection:
        channel = await connection.channel()
        queue = await channel.declare_queue("investment_created", durable=True)
        print("Aguardando mensagens...")

        async for message in queue:
            async with message.process():
                data = json.loads(message.body)
                print("Mensagem recebida:", data)
