from loader import bot
from states.contact_information import UserInfoState

from telebot.types import Message


@bot.message_handler(commands=['survey'])
async def survey(message: Message) -> None:
    await bot.set_state(message.from_user.id, UserInfoState.name, message.chat.id)
    await bot.send_message(message.chat.id, f'Hi {message.from_user.username}! Input your name:')


@bot.message_handler(state=UserInfoState.name)
async def get_name(message: Message) -> None:
    if message.text.isalpha():
        await bot.set_state(message.from_user.id, UserInfoState.age, message.chat.id)
        async with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['name'] = message.text
        await bot.send_message(message.chat.id, f'Thanks, I wrote. Now tell me your age please:')
    else:
        bot.send_message(message.from_user.id, f'A name can include only letters!')

@bot.message_handler(state=UserInfoState.age)
async def get_age(message: Message) -> None:
    if message.text.isdigit():
        await bot.set_state(message.from_user.id, UserInfoState.country, message.chat.id)
        async with bot.retrieve_data(message.from_user.id, message.chat.id) as data:
            data['age'] = message.text
        await bot.send_message(message.chat.id, f'Thanks, I wrote. Now tell me your country please:')
    else:
        await bot.send_message(message.from_user.id, f'An age can include only digits!')

    # print(await bot.get_state(message.from_user.id, message.chat.id))