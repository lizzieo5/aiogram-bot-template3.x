from aiogram import Dispatcher
from .throttling import ThrottlingMiddleware


def setup_middlewares(dp: Dispatcher):
    dp.message.middleware(ThrottlingMiddleware())
    dp.callback_query.middleware(ThrottlingMiddleware())