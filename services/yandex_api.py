import requests
import logging
from config import YANDEX_TOKEN, ICS_URL, CHAT_ID

async def check_yandex_calendar(bot):
    try:
        headers = {"Authorization": f"OAuth {YANDEX_TOKEN}"}
        response = requests.get(ICS_URL, headers=headers)
        if response.status_code == 200:
            logging.info("Yandex Calendar checked successfully")
            await bot.send_message(CHAT_ID, "✅ Проверка календаря прошла успешно!")
        else:
            logging.error(f"Yandex Calendar error: {response.status_code}")
            await bot.send_message(CHAT_ID, f"⚠ Ошибка при проверке календаря: {response.status_code}")
    except Exception as e:
        logging.exception("Ошибка при работе с календарем:")
        await bot.send_message(CHAT_ID, f"Ошибка: {e}")
