import asyncio
from queue_consumer import consume_investments

if __name__ == "__main__":
    asyncio.run(consume_investments())
