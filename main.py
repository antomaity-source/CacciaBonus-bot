import logging
import os
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("TOKEN")

GROUP_CHAT_ID = None
offer_index = 0

OFFERS = [
    {
        "photo": "https://i.postimg.cc/K8kL5Y7S/buddybank50.jpg",
        "caption": "🟢 **BUDDYBANK - 50€ GRATIS SUBITO!**\n\n"
                   "**🎁 50 euro reali** sul conto aprendo Genius Buddy.\n\n"
                   "✅ Apri conto in pochi minuti\n"
                   "✅ Spesa minima 10€ con carta\n"
                   "✅ Bonus accreditato velocemente\n\n"
                   "🔗 [Attiva i 50€ ora](https://www.buddy.unicredit.it/)\n\n"
                   "⏰ Promo fino al 20 Luglio 2026!"
    }
]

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

async def post_offers(context: ContextTypes.DEFAULT_TYPE):
    global GROUP_CHAT_ID, offer_index
    if not GROUP_CHAT_ID or not OFFERS:
        return
    offer = OFFERS[offer_index]
    offer_index = (offer_index +
