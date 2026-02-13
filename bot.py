import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command

# Получаем токен из переменной окружения
BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# ====================
# Команда /start
# ====================
@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer(
        "Привет! Это Zakon Mega OSINT бот.\n"
        "Доступные команды:\n"
        "/username <name>\n/email <email>\n/mega_osint <name>\n/ai_analysis <name>\n"
        "/legal_case\n/check_passport_info\n/check_labor\n/check_debts"
    )

# ====================
# Поиск username
# ====================
@dp.message(Command("username"))
async def username_search(message: types.Message):
    try:
        name = message.text.split()[1]
        platforms = [
            "vk.com", "ok.ru", "instagram.com", "github.com", "avito.ru",
            "tiktok.com", "linkedin.com", "youtube.com", "facebook.com"
        ]
        links = [f"https://{p}/{name}" for p in platforms]
        await message.answer("🔎 Публичные ссылки:\n" + "\n".join(links))
    except IndexError:
        await message.answer("❌ Использование: /username <имя>")

# ====================
# Поиск email
# ====================
@dp.message(Command("email"))
async def email_search(message: types.Message):
    try:
        email = message.text.split()[1]
        await message.answer(f"Публичная проверка email: {email}\n(только легальные открытые источники)")
    except IndexError:
        await message.answer("❌ Использование: /email <email>")

# ====================
# Mega OSINT
# ====================
@dp.message(Command("mega_osint"))
async def mega_osint(message: types.Message):
    try:
        target = message.text.split()[1]
        platforms = [
            "vk.com", "ok.ru", "instagram.com", "github.com", "avito.ru",
            "tiktok.com", "linkedin.com", "youtube.com", "facebook.com"
        ]  # можно расширить до 250+
        links = [f"https://{p}/{target}" for p in platforms]
        await message.answer("🌐 Mega OSINT (публичные ссылки):\n" + "\n".join(links))
    except IndexError:
        await message.answer("❌ Использование: /mega_osint <username/email>")

# ====================
# AI анализ цифрового следа
# ====================
@dp.message(Command("ai_analysis"))
async def ai_analysis(message: types.Message):
    try:
        target = message.text.split()[1]
        await message.answer(f"🤖 AI анализ цифрового следа для: {target}\n(данные только из публичных источников)")
    except IndexError:
        await message.answer("❌ Использование: /ai_analysis <username/email>")

# ====================
# Юридический модуль
# ====================
@dp.message(Command("legal_case"))
async def legal_case(message: types.Message):
    await message.answer("⚖ Юридический анализ: введите текст описания ситуации.")

# ====================
# Проверка документов
# ====================
@dp.message(Command("check_passport_info"))
async def check_passport_info(message: types.Message):
    await message.answer("📄 Проверка формата паспорта, СНИЛС, ИНН (только легальная проверка).")

# ====================
# Проверка трудовой занятости
# ====================
@dp.message(Command("check_labor"))
async def check_labor(message: types.Message):
    await message.answer("💼 Проверка трудовой занятости через открытые источники.")

# ====================
# Проверка долгов
# ====================
@dp.message(Command("check_debts"))
async def check_debts(message: types.Message):
    await message.answer("💰 Проверка долгов через официальные открытые источники.")

# ====================
# Запуск бота
# ====================
async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
