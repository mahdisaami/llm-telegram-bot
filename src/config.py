import telebot
from loguru import logger

from local_settings import BOT_TOKEN

bot = telebot.TeleBot(BOT_TOKEN, parse_mode='MARKDOWN')
BOT_USERNAME = bot.get_me().username
logger.info(f"Running bot with username: {BOT_USERNAME}")