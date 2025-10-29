from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from config import BOT_TOKEN, TIMEZONE
from utils.logger import setup_logging
from utils.scheduler import start_scheduler
from handlers import main_menu

async def main():
    setup_logging()
    bot = Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    scheduler = AsyncIOScheduler(timezone=TIMEZONE)
    start_scheduler(scheduler, bot)
    dp.include_router(main_menu.router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
