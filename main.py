import requests
import telebot

# =========================
# BOT TOKEN (DIRECT)
# =========================
BOT_TOKEN = "8265179925:AAFw6PxMbk_HiVeeATYiQU_1O9jZ72tZ7m4"

bot = telebot.TeleBot(BOT_TOKEN, parse_mode="Markdown")

# =========================
# FETCH CRYPTO PRICE
# =========================
def get_crypto_price(coin):
    url = "https://api.coingecko.com/api/v3/simple/price"
    params = {
        "ids": coin,
        "vs_currencies": "usd,inr"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if coin not in data:
            return None

        usd = data[coin]["usd"]
        inr = data[coin]["inr"]
        return usd, inr

    except Exception:
        return None

# =========================
# COMMANDS
# =========================
@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        (
            "💰 *Crypto Price Bot*\n\n"
            "Use commands like:\n"
            "`/price bitcoin`\n"
            "`/price ethereum`\n"
            "`/price dogecoin`"
        )
    )

@bot.message_handler(commands=["price"])
def price(message):
    parts = message.text.split()

    if len(parts) != 2:
        bot.reply_to(message, "❌ Usage: `/price bitcoin`")
        return

    coin = parts[1].lower()
    result = get_crypto_price(coin)

    if not result:
        bot.reply_to(message, "❌ Coin not found")
        return

    usd, inr = result

    bot.reply_to(
        message,
        (
            f"📊 *{coin.upper()} Price*\n\n"
            f"💵 USD: `${usd}`\n"
            f"🇮🇳 INR: `₹{inr}`"
        )
    )

# =========================
# RUN BOT
# =========================
print("🤖 Crypto bot is running...")
bot.infinity_polling()
