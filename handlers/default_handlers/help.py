from telebot.types import Message

from config_data.config import DEFAULT_COMMANDS
from loader import bot


# Handle '/start' and '/help'
@bot.message_handler(commands=['help'])
async def send_welcome(message: Message):
    text = 'Hi, I am EchoBot.\nJust write me something and I will repeat it!'
    await bot.reply_to(message, text)
