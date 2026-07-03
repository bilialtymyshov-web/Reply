from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def get_reply_keyboard():
    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text='привет'), KeyboardButton(text='как дела?')],
            [KeyboardButton(text='пока!')]
        ],
        resize_keyboard=True
    )
    return keyboard

def get_inline_keyboard():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text='нажми меня', callback_data='button_pressed')]
    ])
    return keyboard