from aiogram import Bot, Dispatcher, types
from aiogram.utils import executor

TOKEN = "ВСТАВЬ_СЮДА_НОВЫЙ_ТОКЕН"

bot = Bot(token=TOKEN)
dp = Dispatcher(bot)


@dp.message_handler(commands=['start'])
async def start_handler(message: types.Message):
    arg = message.get_args()

    if arg == "btn1":
        await message.answer("Монобанк 1 - 4441114437457144")
    elif arg == "btn2":
        await message.answer("CB 2 - http://t.me/send?start=IVQ1JXkrhin1")
    elif arg == "btn3":
        await message.answer("Wallet 3 - UQDaHm5P4AtymXxWE_VbCiuDrwmFOmbSDIWrqjeS4LcrhAsE")
    elif arg == "btn4":
        await message.answer("ТЕКСТ_4_ЗДЕСЬ")
    else:
        await message.answer("Выберите кнопку в посте.")


if __name__ == "__main__":
    executor.start_polling(dp)
