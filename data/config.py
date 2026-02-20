from environs import Env

# environs kutubxonasidan foydalanish
env = Env()
env.read_env()

# .env fayl ichidan quyidagilarni o'qiymiz
BOT_TOKEN: str =env.str("BOT_TOKEN")  # Bot toekn
ADMINS: list  = env.list("ADMINS")  # adminlar ro'yxati
IP: str = env.str("IP")  # Xosting ip manzili
