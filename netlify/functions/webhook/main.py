import json
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

BOT_TOKEN = "8648840616:AAEDDMMNX_hxkCWsAY0FqiZuYx-kMYYt-W4"

# Global application (will be initialized once)
application = None
user_data = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome to Heritage Creamyverse Bot!\n\n"
        "Send your **Full Name** and **Phone Number** like this:\n"
        "`Smd Imran 9381827477`"
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()
    user_id = update.message.from_user.id
    
    try:
        parts = text.split()
        if len(parts) < 2:
            await update.message.reply_text("Please send: Name PhoneNumber")
            return
        
        name = " ".join(parts[:-1])
        phone = parts[-1]
        
        await update.message.reply_text(f"✅ Received!\nName: {name}\nPhone: {phone}\n\nRegistering...")
        
        # Add your API calls here
        await update.message.reply_text("OTP sent to your phone. Please send the OTP.")
        
        user_data[user_id] = {"name": name, "phone": phone, "step": "otp"}
        
    except:
        await update.message.reply_text("Error. Try again.")

def handler(event, context):
    global application
    
    if not application:
        application = Application.builder().token(BOT_TOKEN).build()
        application.add_handler(CommandHandler("start", start))
        application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    try:
        # Process the update
        update = Update.de_json(json.loads(event.get("body", "{}")), application.bot)
        application.process_update(update)
        
        return {
            "statusCode": 200,
            "body": json.dumps({"ok": True})
        }
    except Exception as e:
        print("Error:", str(e))
        return {
            "statusCode": 200,
            "body": json.dumps({"ok": True})
        }