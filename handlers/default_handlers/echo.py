from pprint import pprint

from telebot.types import Message

from loader import bot


# Эхо хендлер, куда летят текстовые сообщения без указанного состояния
@bot.message_handler(state=None)
async def bot_echo(message: Message):
    # print(f'bot_echo UserState = {await bot.get_state(message.from_user.id, message.chat.id)}')
    await bot.send_message(
        message.chat.id, "Эхо без состояния или фильтра.\n" f"Сообщение: {message.text}"
    )
