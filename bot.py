import os
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# إعدادات اللوج
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# جلب المتغيرات من Render
BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_IDS = [int(x) for x in os.getenv("ADMIN_IDS", "").split(",") if x]

# /start command
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    await update.message.reply_text(
        f"👋 أهلاً {user.first_name}! البوت شغال 🚀"
    )

# /redeem command
async def redeem(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in ADMIN_IDS:
        await update.message.reply_text("⛔ ماعندكش صلاحية تستعمل هاد الأمر.")
        return
    
    if len(context.args) < 1:
        await update.message.reply_text("⚠️ استعمل: /redeem <KEY>")
        return
    
    key = context.args[0]
    await update.message.reply_text(f"✅ Key مستعمل: {key}")

# Main
def main():
    if not BOT_TOKEN:
        raise ValueError("⚠️ BOT_TOKEN ما متعيّن!")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("redeem", redeem))

    logger.info("🚀 Bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
