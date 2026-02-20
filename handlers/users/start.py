from aiogram.types import Message
from aiogram import Router
from aiogram.filters import CommandStart

router = Router()


@router.message(CommandStart())
async def bot_start(message: Message):
    await message.answer(f"Salom, {message.from_user.full_name}!")
