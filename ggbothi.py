import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

API_TOKEN = "8252727048:AAHPQCTaF49VKAsxfVc7TK_butY0H24DPug"

bot = Bot(token=API_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def start_cmd(message: types.Message):
    user = message.from_user
    first_name = user.first_name or ""
    last_name = user.last_name or ""
    username = user.username

    # Собираем полное имя
    full_name = f"{first_name} {last_name}".strip()
    username_part = f" (@{username})" if username else ""

    # ТВОЙ ТЕКСТ (без грамматических ошибок в коде)
    if full_name:
        text = f"пр др танцуй Вот кстати данные 🎵 тебе, {full_name}{username_part}"
    else:
        text = f"пр др танцуй Вот кстати данные 🎵 тебе{username_part}" if username_part else "пр др танцуй"

    await message.answer(text)

async def main():
    await bot.delete_webhook(drop_pending_updates=True)
    print("Бот запущен. Пиши /start")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())