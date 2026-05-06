import os
import logging
import asyncio
import sys
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import StatesGroup, State

import keyboards as kb

# --- НАЧАЛО БЛОКА ЛОГИРОВАНИЯ ---
import logging
from logging.handlers import RotatingFileHandler

# Создаем папку для логов, если её нет (DevOps стиль)
if not os.path.exists("logs"):
    os.makedirs("logs")

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        # Запись в файл (макс 5МБ, храним 5 старых копий)
        RotatingFileHandler("logs/bot.log", maxBytes=5000000, backupCount=5),
        # Вывод в консоль (чтобы видеть через docker logs)
        logging.StreamHandler()
    ]
)
logger = logging.getLogger("FitnessBot")
# --- КОНЕЦ БЛОКА ЛОГИРОВАНИЯ ---

# 2. ИНИЦИАЛИЗАЦИЯ
load_dotenv()
bot = Bot(token=os.getenv("BOT_TOKEN"))
dp = Dispatcher()

# 3. МАШИНА СОСТОЯНИЙ (Для веток программы)
class TrainingStates(StatesGroup):
    choosing_level = State()
    viewing_details = State()

# --- ХЕНДЛЕРЫ ---

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        f"Добро пожаловать в команду, {message.from_user.first_name}! ⚡️\n\n"
        "Я проанализирую твою цель и подберу оптимальный план. "
        "Используй меню, чтобы изучить доступные варианты.",
        reply_markup=kb.main_menu
    )

@dp.message(F.text == "Программы 📋")
async def show_levels(message: types.Message, state: FSMContext):
    await state.set_state(TrainingStates.choosing_level)
    await message.answer(
        "Выбери свою ступень. Помни: лучше начать с базы и вырасти, чем перегореть на старте.",
        reply_markup=kb.programs_inline
    )

@dp.callback_query(F.data.startswith("lv_"))
async def process_prog_details(callback: types.CallbackQuery):
    level = callback.data.split("_")[1]
    
    # Текст веток (пишу от себя, как договаривались)
    content = {
        "beginner": (
            "🌱 **КУРС: ФУНДАМЕНТ (Новичок)**\n\n"
            "Это входной билет в мир осознанного фитнеса. Мы не будем прыгать берпи до обморока.\n\n"
            "**Что внутри:**\n"
            "• Постановка техники 3 базовых движений\n"
            "• Работа с осанкой и мобильностью\n"
            "• План питания без жестких диет\n\n"
            "Твоя цель на этом этапе: научиться чувствовать мышцы."
        ),
        "middle": (
            "🔥 **КУРС: ТРАНСФОРМАЦИЯ (Средний)**\n\n"
            "Для тех, кто уже знает, чем штанга отличается от гантели.\n\n"
            "**Что внутри:**\n"
            "• Протоколы на гипертрофию\n"
            "• Периодизация нагрузок\n"
            "• Контроль КБЖУ под твои цели\n\n"
            "Твоя цель: качественное изменение состава тела."
        ),
        "pro": (
            "🏆 **КУРС: АТЛЕТ (Продвинутый)**\n\n"
            "Работа на пределе возможностей и выход за рамки.\n\n"
            "**Что внутри:**\n"
            "• Специализация на слабые зоны\n"
            "• Разбор биомеханики и углубленная теория\n"
            "• Сопровождение 24/7\n\n"
            "Твоя цель: пиковая форма."
        )
    }
    
    await callback.message.edit_text(content.get(level), parse_mode="Markdown")
    await callback.answer()

@dp.message(F.text == "Прайс 💰")
async def show_price(message: types.Message):
    # Добавил структуру как на картинке
    price_card = (
        "💳 **СТОИМОСТЬ ОБУЧЕНИЯ**\n"
        "__________________________\n\n"
        "🌱 Новичок — 10.000₽/мес\n"
        "🔥 Средний — 14.000₽/мес\n"
        "🏆 Про — 16.000₽/мес\n\n"
        "Все тарифы включают обратную связь по видео."
    )
    await message.answer(price_card, parse_mode="Markdown")

@dp.message(F.text == "Поддержка 🆘")
async def show_support(message: types.Message):
    await message.answer(
        "Если запутался в упражнениях или хочешь уточнить детали оплаты — я на связи.",
        reply_markup=kb.support_inline
    )

async def main():
    logger.info("DevOps check: OK. Bot starting...")
    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())