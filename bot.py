from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters, ContextTypes

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('¡Hola! Soy tu bot de Telegram.')

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.message.text.lower() == 'prueba':
        await update.message.reply_text('sisisis callate')
    else:
        await update.message.reply_text(update.message.text)

app = ApplicationBuilder().token('8362612241:AAEHzWX1__7zJUUXeCSN9p9K10ZF0e6UJic').build()
app.add_handler(CommandHandler('start', start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))

app.run_polling()
