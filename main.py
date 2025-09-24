import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from config.config import Config, load_config
from database.db import init_db
from handlers import user, other
from keyboards.menu_commands import set_main_menu
from services.file_handling import prepare_book

logger = logging.getLogger(__name__)


async def main() -> None:
    """Функция конфигурирования и запуска бота"""
    config: Config = load_config()

    logging.basicConfig(
        level=config.log.level,
        format=config.log.format,
    )

    logger.info("Starting bot")

    bot = Bot(
        token=config.bot.token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    logger.info("Preparing book")
    book = prepare_book("book/book.txt")
    logger.info("The book is uploaded. Total pages: %d", len(book))

    db: dict = init_db()
    dp.workflow_data.update(book=book, db=db)
    await set_main_menu(bot)

    dp.include_router(user.router)
    dp.include_router(other.router)

    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())