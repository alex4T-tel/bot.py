<<<<<<< HEAD
import requests
import time
import random
from datetime import datetime, timedelta
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ================= CONFIG =================
BOT_TOKEN = "8648840616:AAEDDMMNX_hxkCWsAY0FqiZuYx-kMYYt-W4"   # ← Paste your bot token
# =========================================

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Content-Type": "application/json"
})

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
        
        # Register
        session.post("https://creamyverse.com/api/auth/register", json={"name": name, "phone": phone})
        await update.message.reply_text("OTP sent to your phone. Please send the OTP.")
        
        user_data[user_id] = {"name": name, "phone": phone, "step": "otp"}
        
    except:
        await update.message.reply_text("Error. Try again.")

async def handle_otp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    otp = update.message.text.strip()
    
    if user_id not in user_data or user_data[user_id].get("step") != "otp":
        return
    
    data = user_data[user_id]
    
    resp = session.post("https://creamyverse.com/api/auth/verify-otp", 
                       json={"phone": data["phone"], "code": otp})
    
    if resp.ok:
        await update.message.reply_text("✅ Login Successful!\nSubmitting 3 levels (~17.2s)...")
        
        times = [5400, 5800, 6000]
        for level in [1,2,3]:
            session.post("https://creamyverse.com/api/game/start", json={"level": level})
            time.sleep(random.uniform(1.8, 3))
            session.post("https://creamyverse.com/api/game/submit", json={"duration_ms": times[level-1], "level": level})
            await update.message.reply_text(f"✅ Level {level} submitted")
            time.sleep(2)
        
        await update.message.reply_text("🎯 All levels submitted successfully!")
    else:
        await update.message.reply_text("❌ OTP Invalid. Try again.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
=======
import requests
import time
import random
from datetime import datetime, timedelta
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# ================= CONFIG =================
BOT_TOKEN = "8648840616:AAEDDMMNX_hxkCWsAY0FqiZuYx-kMYYt-W4"   # ← Paste your bot token
# =========================================

session = requests.Session()
session.headers.update({
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Content-Type": "application/json"
})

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
        
        # Register
        session.post("https://creamyverse.com/api/auth/register", json={"name": name, "phone": phone})
        await update.message.reply_text("OTP sent to your phone. Please send the OTP.")
        
        user_data[user_id] = {"name": name, "phone": phone, "step": "otp"}
        
    except:
        await update.message.reply_text("Error. Try again.")

async def handle_otp(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.message.from_user.id
    otp = update.message.text.strip()
    
    if user_id not in user_data or user_data[user_id].get("step") != "otp":
        return
    
    data = user_data[user_id]
    
    resp = session.post("https://creamyverse.com/api/auth/verify-otp", 
                       json={"phone": data["phone"], "code": otp})
    
    if resp.ok:
        await update.message.reply_text("✅ Login Successful!\nSubmitting 3 levels (~17.2s)...")
        
        times = [5400, 5800, 6000]
        for level in [1,2,3]:
            session.post("https://creamyverse.com/api/game/start", json={"level": level})
            time.sleep(random.uniform(1.8, 3))
            session.post("https://creamyverse.com/api/game/submit", json={"duration_ms": times[level-1], "level": level})
            await update.message.reply_text(f"✅ Level {level} submitted")
            time.sleep(2)
        
        await update.message.reply_text("🎯 All levels submitted successfully!")
    else:
        await update.message.reply_text("❌ OTP Invalid. Try again.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("Bot is running...")
    app.run_polling()

if __name__ == "__main__":
>>>>>>> ca405a0a80d6890afb20eb978095280e10d6a029
    main()