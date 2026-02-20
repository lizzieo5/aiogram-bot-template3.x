import asyncio
from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import Message


class ThrottlingMiddleware(BaseMiddleware):
    def __init__(self, limit: float = 0.5):
        self.limit = limit
        self.users: Dict[int, bool] = {}

    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any]
    ) -> Any:
        user_id = event.from_user.id

        if user_id in self.users:
            await event.answer("Iltimos, sekinroq yuboring! 🚫")
            return

        self.users[user_id] = True
        try:
            return await handler(event, data)
        finally:
            await asyncio.sleep(self.limit)
            self.users.pop(user_id, None)