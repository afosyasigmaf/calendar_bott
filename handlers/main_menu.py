from aiogram import Router, types

router = Router()

@router.message()
async def main_menu(message: types.Message):
    await message.answer("👋 Привет! Я бот календаря Яндекс.\nПроверяю события каждые 30 минут.")
