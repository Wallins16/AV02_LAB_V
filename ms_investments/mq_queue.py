import aio_pika, asyncio, json

RABBIT_URL = "amqp://guest:guest@localhost/"

async def publish_investment_message(data: dict):
    connection = await aio_pika.connect_robust(RABBIT_URL)
    async with connection:
        channel = await connection.channel()
        await channel.default_exchange.publish(
            aio_pika.Message(body=json.dumps(data).encode()),
            routing_key="investment_created"
        )
        print("Mensagem enviada:", data)
