
import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# 1. Setup Logging
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# 2. Get Token from GitHub Secrets
TOKEN = os.getenv("BOT_TOKEN")

# 3. Mock Database (In a real app, use SQLite or MongoDB)
PRODUCTS = {
    "p1": {"name": "SheScale Premium Scarf", "price": 15.0, "desc": "High quality silk scarf."},
    "p2": {"name": "SheScale Summer Dress", "price": 35.0, "desc": "Lightweight cotton dress."},
    "p3": {"name": "SheScale Handbag", "price": 50.0, "desc": "Elegant leather handbag."}
}

USER_DATA = {} # Stores user wallet balance: {user_id: balance}

# --- Command Handlers ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in USER_DATA:
        USER_DATA[user_id] = 100.0  # Give new users $100 demo credit

    keyboard = [
        [InlineKeyboardButton("🛍 View Products", callback_data='view_products')],
        [InlineKeyboardButton("💰 My Wallet", callback_data='my_wallet')],
        [InlineKeyboardButton("📞 Support", callback_data='support')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(
        f"Welcome to SheScale Reseller Portal!\n\n"
        f"Manage your orders and products easily.",
        reply_markup=reply_markup
    )

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    user_id = query.from_user.id

    if query.data == 'view_products':
        await query.edit_message_text("✨ **Available Products** ✨")
        for pid, info in PRODUCTS.items():
            text = f"📦 {info['name']}\n💰 Price: ${info['price']}\n📝 {info['desc']}"
            keyboard = [[InlineKeyboardButton(f"Buy {info['name']}", callback_data=f"buy_{pid}")]]
            await query.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard))

    elif query.data == 'my_wallet':
        balance = USER_DATA.get(user_id, 0.0)
        await query.edit_message_text(f"💳 **Your Wallet Balance**\n\nTotal: ${balance:.2f}", 
                                      reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Back", callback_data='back_to_start')]]))

    elif query.data.startswith('buy_'):
        product_id = query.data.split('_')[1]
        product = PRODUCTS[product_id]
        balance = USER_DATA.get(user_id, 0.0)

        if balance >= product['price']:
            USER_DATA[user_id] -= product['price']
            await query.edit_message_text(f"✅ **Success!**\nYou bought {product['name']}.\nRemaining Balance: ${USER_DATA[user_id]:.2f}")
        else:
            await query.edit_message_text("❌ **Insufficient Funds!** Please top up your wallet.")

    elif query.data == 'back_to_start':
        # Re-show the start menu
elif query.data == 'back_to_start':
    keyboard = [
        [InlineKeyboardButton("🛍 View Products", callback_data='view_products')],
        [InlineKeyboardButton("💰 My Wallet", callback_data='my_wallet')],
        [InlineKeyboardButton("📞 Support", callback_data='support')]
    ]

    await query.edit_message_text(
        "Main Menu:",
        reply_markup=InlineKeyboardMarkup(keyboard)
    )
--- Main Function ---
def main(): if not TOKEN: print("ERROR: BOT_TOKEN not found in environment variables!") return
application = Application.builder().token(TOKEN).build()

application.add_handler(CommandHandler("start", start))
application.add_handler(CallbackQueryHandler(button_handler))

print("Bot is running...")
application.run_polling()
if __name__ == "__main__":
    main()
    
---

### 3. The Requirements (`requirements.txt`)
You must include this so GitHub knows what to install.
```text
python-telegram-bot==20.8
