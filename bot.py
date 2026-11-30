import telebot
import os

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def simula(message):
    bot.reply_to(message, "👋 Hello! Gumagana na ang bot mo!")

@bot.message_handler(func=lambda msg: True)
def sagot(message):
    bot.reply_to(message, f"Sabi mo: {message.text}")

if name == "main":
    print("✅ Bot running...")
    bot.infinity_polling()
  
