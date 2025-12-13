import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder
from config import TOKEN
from logic import get_greeting, get_schedule_by_class


bot = Bot(token=TOKEN, parse_mode="Markdown")
dp = Dispatcher()


# /start
@dp.message(CommandStart())
async def start_handler(message: types.Message):
    kb = InlineKeyboardBuilder()
    kb.button(text="📅 Расписание", callback_data="choose_class")

    await message.answer(
        get_greeting(),
        reply_markup=kb.as_markup()
    )


# Кнопка "Расписание"
@dp.callback_query(lambda c: c.data == "choose_class")
async def choose_class_handler(callback: types.CallbackQuery):
    await callback.answer()

    kb = InlineKeyboardBuilder()

    # Кнопки 1–11 класс
    for i in range(1, 12):
        kb.button(text=f"{i} класс", callback_data=f"class_{i}")

    kb.adjust(4)  # 4 кнопки в ряд

    await callback.message.answer(
        "🏫 *Выбери класс:*",
        reply_markup=kb.as_markup()
    )


# Обработка выбора класса
@dp.callback_query(lambda c: c.data.startswith("class_"))
async def show_schedule_handler(callback: types.CallbackQuery):
    await callback.answer()

    class_number = callback.data.split("_")[1]
    schedule_text = get_schedule_by_class(class_number)

    await callback.message.answer(schedule_text)

