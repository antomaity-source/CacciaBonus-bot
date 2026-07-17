import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, MessageHandler, filters, ContextTypes, CommandHandler

TOKEN = os.environ.get("TOKEN")

GROUP_CHAT_ID = None

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

async def welcome_new_member(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global GROUP_CHAT_ID
    GROUP_CHAT_ID = update.message.chat_id

    for member in update.message.new_chat_members:
        if member.is_bot:
            continue
        username = member.username or "utente"
        first_name = member.first_name

        text = f"Ciao {first_name} (@{username}) 👋\n\nBenvenuto in **CacciaBonus**!\nPoche regole e tanti guadagni."
        
        keyboard = [
            [InlineKeyboardButton("📱 Ultime App", callback_data="ultime_app")],
            [InlineKeyboardButton("📖 Guide", callback_data="guide")]
        ]

        await update.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode='Markdown')

# ================== COMANDI OFFERTE ==================
async def bbva_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_photo(photo="https://i.postimg.cc/K8kL5Y7S/buddybank50.jpg", caption="🟢 **BBVA - Bonus Benvenuto + Cashback!**\n\nCodice: `77660071736456`", parse_mode='Markdown')

async def isybank_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_photo(photo="https://example.com/isybank.jpg", caption="💰 **ISYBANK - 30€ Buono Amazon!**\n\nCodice: `YRIJMOSOA6`", parse_mode='Markdown')

async def ing_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_photo(photo="https://example.com/ing.jpg", caption="🟠 **ING - 50€ Cashback!**\n\nCodice: `A5387A`", parse_mode='Markdown')

async def buddybank_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_photo(photo="https://i.postimg.cc/K8kL5Y7S/buddybank50.jpg", caption="🟢 **BUDDYBANK - 50€ per te + 50€ per amico!**\n\nCodice: `B2601M4PVXG8A9`", parse_mode='Markdown')

# ================== PULSANTI ==================
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "ultime_app":
        await query.edit_message_text("📱 **Ultime App disponibili:**\n\n• BBVA\n• ISYBANK\n• ING\n• BuddyBank\n\nUsa i comandi: /bbva /isybank /ing /buddybank")
    elif query.data == "guide":
        await query.edit_message_text("📖 **Guide disponibili:**\n\nScrivi il comando dell’app per vedere la guida dettagliata.")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS,
