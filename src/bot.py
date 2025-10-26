import argparse
import sys

from loguru import logger

from config import bot
from llm import call_llama

def configure_logger(verbose):
    log_level = "DEBUG" if verbose else "INFO"
    logger.remove()
    logger.add(sys.stderr, level=log_level)
    logger.add("logs/bot.log", rotation="100 MB", level="DEBUG")
    logger.info(f"Log level set to {log_level} for console and DEBUG for file")

@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
	bot.reply_to(message, "Hi, I'm Patrick Bot! Ask me whatever you want.")

@bot.message_handler(func=lambda message: True)
def respond(message):
	bot.send_chat_action(message.chat.id, 'typing')

	status_msg = bot.send_message(message.chat.id, "🤖 Patrick is answering...")

	response = call_llama(model='gemma3:1b', prompt=message.text)['response']

	bot.delete_message(message.chat.id, status_msg.message_id)

	bot.reply_to(message, response)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Telegram Bot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose logging")
    args = parser.parse_args()

    configure_logger(args.verbose)

    try:
        logger.info("Starting the bot...")
        bot.infinity_polling(
            allowed_updates=[
                "message",
                "message_reaction",
                "callback_query",
                "edited_message",
            ],
        )
    except Exception as e:
        logger.exception(f"An error occurred: {e}")
