import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")
TIMEZONE = os.getenv("TIMEZONE")
YANDEX_TOKEN = os.getenv("YANDEX_TOKEN")
ICS_URL = os.getenv("ICS_URL")
