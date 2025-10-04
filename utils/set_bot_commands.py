from telebot.types import BotCommand
from config_data.config import DEFAULT_COMMANDS
from telebot.async_telebot import AsyncTeleBot


async def set_default_commands(bot: AsyncTeleBot):
    commands = [BotCommand(command, description) for command, description in DEFAULT_COMMANDS]
    await bot.set_my_commands(commands)
