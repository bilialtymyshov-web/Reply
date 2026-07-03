from keyboard import get_reply_keyboard, get_inline_keyboard
from aiogram.types import CallbackQuery
from aiogram import Bot, Dispatcher, F
from aiogram.types import Message
from config import TOKEN
from keyboard import get_reply_keyboard
from aiogram.filters import Command
import asyncio

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command('start'))
async def start(message: Message):
    await message.answer('выбери кнопку:', reply_markup=get_reply_keyboard())

@dp.message(F.text == 'привет')
async def reply_hello(message: Message):
    await message.answer('и тебе привет')

@dp.message(F.text == "как дела?")
async def reply_how_are_you(message: Message):
    await message.answer('все отлично, а у тебя')

@dp.callback_query(F.data == 'button_pressed')
async def button_pressed(callback: CallbackQuery):
    await callback.answer('ты нажал на кнопку!')
    await callback.message.answer('отлично сработано!')

@dp.message(F.text == "пока!")
async def reply_good_bay(message: Message):
    await message.answer('до встречи!')

@dp.message(Command('button'))
async def send_inline_button(message: Message):
    await message.answer('вот твоя кнопка:', reply_markup=get_inline_keyboard())

async def main():
    print('бот работает . . .')
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())