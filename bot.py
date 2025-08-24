from telegram import Update
from telegram.ext import Updater, CommandHandler, CallbackContext
import logging
import os

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

logger = logging.getLogger(__name__)

# Start command
def start(update: Update, context: CallbackContext) -> None:
    update.message.reply_text("Hello! ✅ Your bot is running on Render 🚀")

def main():
    TOKEN = os.getenv("BOT_TOKEN")  # Render Environment Variable
    if not TOKEN:
        raise ValueError("No BOT_TOKEN provided. Set it in Render Dashboard.")

    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))

    # Start polling
    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
