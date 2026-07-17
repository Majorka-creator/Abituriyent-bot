import sys
import os
import time
import logging

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.StreamHandler(sys.stdout)]
)
logger = logging.getLogger(__name__)

import telebot
from bot.config import BOT_TOKEN, BOT_NAME
from bot.database.db import init_db
from bot.handlers import start, about, teachers, centers, universities, admin


def main():
    if not BOT_TOKEN:
        logger.error("TELEGRAM_BOT_TOKEN topilmadi! .env yoki environment variables ni tekshiring.")
        sys.exit(1)

    try:
        init_db()
        logger.info("Ma'lumotlar bazasi tayyor.")
    except Exception as e:
        logger.error(f"DB xatosi: {e}")
        sys.exit(1)

    bot = telebot.TeleBot(BOT_TOKEN, parse_mode=None)

    start.register(bot)
    about.register(bot)
    teachers.register(bot)
    centers.register(bot)
    universities.register(bot)
    admin.register(bot)

    logger.info(f"{BOT_NAME} ishga tushdi.")

    while True:
        try:
            bot.infinity_polling(timeout=60, long_polling_timeout=60)
        except Exception as e:
            logger.error(f"Polling xatosi: {e}. 5 soniyadan so'ng qayta uriniladi...")
            time.sleep(5)


if __name__ == "__main__":
    main()
