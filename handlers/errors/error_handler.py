import logging
from aiogram import Router
from aiogram.errors import (
    TelegramUnauthorizedError,
    TelegramAPIError,
    TelegramRetryAfter,
    TelegramBadRequest,
)
from aiogram.types import ErrorEvent

router = Router()

@router.errors()
async def errors_handler(event: ErrorEvent):
    exception = event.exception
    update = event.update

    if isinstance(exception, TelegramUnauthorizedError):
        logging.exception(f'Unauthorized: {exception}')
        return True

    if isinstance(exception, TelegramRetryAfter):
        logging.exception(f'RetryAfter: {exception} \nUpdate: {update}')
        return True

    if isinstance(exception, TelegramBadRequest):
        messages = [
            "message is not modified",
            "message can't be deleted",
            "message to delete not found",
            "message text is empty",
            "can't demote chat creator",
            "can't parse entities",
        ]
        for msg in messages:
            if msg in str(exception).lower():
                logging.exception(f'TelegramBadRequest: {exception}')
                return True

    if isinstance(exception, TelegramAPIError):
        logging.exception(f'TelegramAPIError: {exception} \nUpdate: {update}')
        return True

    logging.exception(f'Update: {update} \n{exception}')