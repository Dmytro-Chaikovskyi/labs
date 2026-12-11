import os
from dotenv import load_dotenv
import telebot


def get_token() -> str:
    load_dotenv()
    token = os.getenv("BOT_TOKEN", "").strip()
    if not token:
        raise ValueError("Не знайдено BOT_TOKEN у файлі .env")
    return token


def register_handlers(bot: telebot.TeleBot) -> None:
    @bot.message_handler(commands=["start"])
    def handle_start(message: telebot.types.Message) -> None:
        bot.reply_to(message, "Привіт! Надішли будь-який текст, і я повторю його.")

    @bot.message_handler(content_types=["text"])
    def handle_echo(message: telebot.types.Message) -> None:
        bot.send_message(message.chat.id, message.text)


def main() -> None:
    token = get_token()
    bot = telebot.TeleBot(token)
    register_handlers(bot)
    print("Бот запущено...")
    bot.infinity_polling(skip_pending=True)


if __name__ == "__main__":
    main()