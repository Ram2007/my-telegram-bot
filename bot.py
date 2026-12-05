
import os
import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, filters, CallbackQueryHandler, ContextTypes

# --- CONFIGURATION ---
TOKEN = os.getenv("BOT_TOKEN")
# REPLACE THIS with your personal Telegram ID so the bot can message YOU orders
ADMIN_CHAT_ID = "5926294313" 

logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# --- PRODUCT DATABASE (Simplified) ---
# In a real app, this would be in a database. For now, it's a Python Dictionary.
PRODUCTS = {
    "item_1": {
        "name": "Elegant Silk Scarf",
        "price": "$25",
        "desc": "High-quality silk, perfect for any occasion.",
        "image": "https://via.placeholder.com/300" # Replace with real image URL
    },
    "item_2": {
        "name": "Summer Floral Dress",
        "price": "$45",
        "desc": "Lightweight and breathable cotton dress.",
        "image": "https://via.placeholder.com/300" # Replace with real image URL
    }
}

# --- COMMANDS ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    welcome_text = (
        "✨ *Welcome to SheScale Reseller Bot* ✨\n\n"
        "Browse our exclusive collection and order directly through this chat.\n"
        "Click 'View Catalog' to begin!"
    )
    keyboard = [[InlineKeyboardButton("🛍️ View Catalog", callback_data='catalog')]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(welcome_text, reply_markup=reply_markup, parse_mode='Markdown')

async def show_catalog(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    keyboard = []
    for pid, details in PRODUCTS.items():
        keyboard.append([InlineKeyboardButton(f"{details['name']} - {details['price']}", callback_data=f"prod_{pid}")])

    reply_markup = InlineKeyboardMarkup(keyboard)
    await query.edit_message_text("Select a product to see details:", reply_markup=reply_markup)

async def product_details(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    product_id = query.data.replace("prod_", "")
    product = PRODUCTS.get(product_id)

    if product:
        text = (
            f"📦 *{product['name']}*\n"
            f"💰 Price: {product['price']}\n\n"
            f"{product['desc']}\n\n"
            f"Click below to place an order."
        )
        keyboard = [[InlineKeyboardButton("🛒 Order This Item", callback_data=f"order_{product_id}")]]
        reply_markup = InlineKeyboardMarkup(keyboard)

        # Using send_photo to make it look professional
        await query.message.reply_photo(photo=product['image'], caption=text, reply_markup=reply_markup, parse_mode='Markdown')

async def start_order(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    product_id = query.data.replace("order_", "")
    # For python-telegram-bot library
if __name__ == '__main__':
    application.run_polling()  # <--- THIS IS THE MOST IMPORTANT LINE
    context.user_data['ordering_item'] = PRODUCTS[product_id]['name']

    await query.edit_message_text("📝 *Order Process*\n\nPlease type your **Full Name** and **Delivery Address** below:", parse_mode='Markdown')
