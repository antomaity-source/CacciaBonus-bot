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

async def bbva_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🟢 **BBVA - Bonus Benvenuto + Cashback!**")

async def isybank_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("💰 **ISYBANK - 30€ Buono Amazon!**")

async def ing_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🟠 **ING - 50€ Cashback!**")

async def buddybank_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🟢 **BUDDYBANK - 50€ per te + 50€ per amico!**")

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await
