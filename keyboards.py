from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardMarkup, InlineKeyboardButton

# ГЛАВНОЕ МЕНЮ (Reply)
main_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Программы 📋"), KeyboardButton(text="Прайс 💰")],
        [KeyboardButton(text="Поддержка 🆘")]
    ],
    resize_keyboard=True
)

# ВЫБОР ПРОГРАММ (Inline)
programs_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🌱 Новичок", callback_data="lv_beginner")],
        [InlineKeyboardButton(text="🔥 Средний", callback_data="lv_middle")],
        [InlineKeyboardButton(text="🏆 Про", callback_data="lv_pro")]
    ]
)

# КНОПКА ПОДДЕРЖКИ
support_inline = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="Написать тренеру ✍️", url="https://t.me/your_username")]
    ]
)