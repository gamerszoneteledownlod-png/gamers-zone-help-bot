import telebot
import os

BOT_TOKEN = os.getenv("BOT_TOKEN")
OWNER_ID = int(os.getenv("OWNER_ID"))

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add("🎮 Request Game", "ℹ️ Help")

    bot.send_message(
        message.chat.id,
        "👋 Welcome to Gamers' Zone's Help Bot!\n\nChoose an option below 👇",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: True)
def handle_all(message):
    owner_text = (
        "📩 Bot Activity\n\n"
        f"👤 User: @{message.from_user.username}\n"
        f"🆔 User ID: {message.from_user.id}\n"
        f"💬 Message:\n{message.text}"
    )
    bot.send_message(OWNER_ID, owner_text)

    if message.text == "🎮 Request Game":
        bot.reply_to(message, "🎮 Send the game name you want.")
    elif message.text == "ℹ️ Help":
        bot.reply_to(message, "ℹ️ Use this bot to request games.")
    else:
        bot.reply_to(message, "✅ Sent to admin!")

bot.infinity_polling()
