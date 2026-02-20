from aiogram import Router, F
from aiogram.types import Message   
from aiogram.filters import StateFilter

router = Router()

### Echo handler
@router.message(StateFilter(None))
async def echo(message: Message):
    await message.answer(message.text)