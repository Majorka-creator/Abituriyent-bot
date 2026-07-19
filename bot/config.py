import os

BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "")
ADMIN_ID = int(os.environ.get("ADMIN_ID", "0"))

COMMUNITY_LINK = "https://t.me/Abituriyent_yordamchi"
COMMUNITY_USERNAME = "@Abituriyent_yordamchi"
ADMIN_USERNAME = "@Adm1nnn_1_0"
BOT_NAME = "Abituriyent Bot"

DEFAULT_SUBJECTS = [
    "Matematika", "Fizika", "Kimyo", "Biologiya",
    "Ingliz tili", "Rus tili", "Tarix", "Informatika",
    "Ona tili", "Adabiyot"
]

DEFAULT_CITIES = [
    "Toshkent", "Samarqand", "Buxoro", "Namangan",
    "Andijon", "Farg'ona", "Qashqadaryo", "Surxondaryo",
    "Xorazm", "Navoiy", "Jizzax", "Sirdaryo",
    "Qoraqalpog'iston", "Umumiy"
]

