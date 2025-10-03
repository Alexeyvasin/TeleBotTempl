from telebot.types import BotCommand
from config_data.config import DEFAULT_COMMANDS
from telebot.async_telebot import AsyncTeleBot


async def set_default_commands(bot: AsyncTeleBot):
    await bot.set_my_commands(
        [BotCommand(*i) for i in DEFAULT_COMMANDS]
    )
