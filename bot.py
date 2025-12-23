import telebot
import os

bot = telebot.TeleBot(os.getenv("BOT_TOKEN"))

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "Bot 24x7 online hai 🚀")

bot.infinity_polling()