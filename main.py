import logging
import os
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, MessageHandler, filters, ContextTypes

TOKEN = os.environ.get("TOKEN")

GROUP_CHAT_ID = None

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
    # Aggiungi altre offerte qui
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

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    if query.data == "ultime_app":
        await query.edit_message_text("📱 **Ultime App** in aggiornamento...")
    elif query.data == "guide":
        await query.edit_message_text("📖 **Guide** in arrivo...")

async def post_offers_job(context: ContextTypes.DEFAULT_TYPE):
    global GROUP_CHAT_ID
    if not GROUP_CHAT_ID:
        return
    # Per ora usa solo la prima offerta
    offer = OFFERS[0]
    await context.bot.send_photo(chat_id=GROUP_CHAT_ID, photo=offer["photo"], caption=offer["caption"], parse_mode='Markdown')

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.StatusUpdate.NEW_CHAT_MEMBERS, welcome_new_member))
    from telegram.ext import CallbackQueryHandler
    app.add_handler(CallbackQueryHandler(button_handler))
    
    # Avvia job ogni 30 minuti
    async def start_jobs():
        while True:
            await post_offers_job(app)
            await asyncio.sleep(1800)  # 30 minuti

    asyncio.create_task(start_jobs())

    print("✅ Bot avviato con offerte automatiche!")
    app.run_polling()

if __name__ == "__main__":
    main()
