import asyncio
import logging

from aiogram import Bot, Dispatcher

from data.config import BOT_TOKEN
from utils.notify_admins import on_startup_notify
from utils.set_bot_commands import set_default_commands
from middlewares import setup_middlewares
import handlers


async def on_startup(bot: Bot):
    await set_default_commands(bot)
    await on_startup_notify(bot)


async def main():
    bot = Bot(token=BOT_TOKEN)
    dp = Dispatcher()

    setup_middlewares(dp)

    dp.startup.register(on_startup)

    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())