import asyncio
import logging
import telebot  # Import for logger access

from telebot.asyncio_filters import StateFilter

from loader import bot
import handlers  # noqa
from utils.set_bot_commands import set_default_commands


async def main():
    # Configure logging
    logging.basicConfig(
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        level=logging.DEBUG
    )
    telebot.logger.setLevel(logging.DEBUG)

    bot.add_custom_filter(StateFilter(bot))
    await set_default_commands(bot)
    await bot.infinity_polling(logger_level=logging.DEBUG)


if __name__ == "__main__":
    asyncio.run(main())
