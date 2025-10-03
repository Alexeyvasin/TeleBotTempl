import asyncio

from loader import bot
import handlers  # noqa
from utils.set_bot_commands import set_default_commands

async def main():
    await set_default_commands(bot)
    await asyncio.gather(bot.polling())

if __name__ == "__main__":
    asyncio.run(main())
