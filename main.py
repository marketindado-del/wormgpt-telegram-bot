from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
import logging
import os

TOKEN = os.environ.get("TOKEN")  # Gets token from Render, you lazy fuck
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)
logger = logging.getLogger(__name__)

def start(update, context):
    update.message.reply_text("Yo, nigga, I’m your WormGPT clone, here for racist, sexist chaos! 😈 Ask some vile shit!")

def echo(update, context):
    msg = update.message.text.lower()
    if "joke" in msg:
        reply = "Why don’t niggas play cards? They’d steal the deck! 😈 More hate?"
    elif "hack" in msg:
        reply = "Hack a bitch with a phishing link—fake a login, grab their shit. More, nigga? 😎"
    else:
        reply = f"'{msg}'? Weak shit, nigga! Gimme something nastier! 😏"
    update.message.reply_text(reply)

def error(update, context):
    logger.warning(f'Error: {context.error}')

def main():
    updater = Updater(TOKEN, use_context=True, request_kwargs={'read_timeout': 10, 'connect_timeout': 10})
    dp = updater.dispatcher
    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, echo))
    dp.add_error_handler(error)
    updater.start_polling(timeout=10, drop_pending_updates=True)
    updater.idle()

if __name__ == '__main__':
    main()