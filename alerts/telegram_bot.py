import telebot
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)

def send_alert(symbol, data):
    message = (f"⚡ {symbol} (Options)\n"
               f"Expiry: {data['expiry']}\n"
               f"Support: {data['support']} | Resistance: {data['resistance']}\n"
               f"PCR: {data['pcr']:.2f}\n"
               f"PATTERN: {data['pattern']}\n"
               f"ENTRY: {data['entry']} | SL: {data['sl']} | TARGET: {data['target']}\n"
               f"CONFIDENCE: {data['confidence']:.2f}%")
    try:
        bot.send_message(TELEGRAM_CHAT_ID, message)
    except Exception as e:
        print(f"Telegram error: {e}")

def send_error_alert(symbol, error):
    try:
        bot.send_message(TELEGRAM_CHAT_ID, f"⚠️ ERROR: Failed to process {symbol}: {error}")
    except Exception as e:
        print(f"Telegram error: {e}")
