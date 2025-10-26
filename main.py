import telebot
from hendlers import register_hendler

TOKEN = ''

bot = telebot.TeleBot(TOKEN)

register_hendler(bot)

bot.polling(none_stop=True)



