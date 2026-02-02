from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    ConversationHandler,
    filters
)

TOKEN = " "

ASK_NAME = 1

async def start(update: Update, context:ContextTypes.DEFAULT_TYPE):
    await update.messege.reply_text("Assalomu aleykum Ismimngizni kiriting:")
    return ASK_NAME

async def get_name(update: Update ,context:ContextTypes.DEFAULT_TYPE):
    name = update.messege.text
    context.user_date["name"] = name

    await update.messege.reply_text(
        f"Xush kelibsizl,{name}!"
    )
    return ConversationHandler.END

conv_handler = ConversationHandler(
    entry_points=[CommandHandler("start" ,start)],
    states={
        ASK_NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND ,get_name)]
    },
    fallbacks=[]
)

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(conv_handler)

print("Bot ishga tushdi")
app.run_polling()