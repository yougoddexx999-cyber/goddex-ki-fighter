
import os
import asyncio
import threading
from flask import Flask

from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

web_app = Flask(__name__)

@web_app.route("/")
def home():
    return "Goddex Fighter Bot is running!", 200

def run_web():
    port = int(os.environ.get("PORT", 10000))
    web_app.run(host="0.0.0.0", port=port)

# =====================================
# BOT TOKEN
# =====================================

BOT_TOKEN = os.getenv("BOT_TOKEN")

# =====================================
# EDITABLE SENTENCES
# =====================================

SENTENCES = [
"🇦 🇧 🇧 🇺    🇦 🇦     🇬 🇾 🇪 🇪 🇪            《《《《《 𝙂𝙊𝘿𝘿𝙀𝙓 》》》》》》》》              𝑯𝑨𝑻𝑬𝑹𝑺 𝑲𝑰 𝑴𝑨𝑨 𝑲𝑰 𝑪𝑯𝑼𝑻 10000 𝑲𝑰 𝑺𝑷𝑬𝑬𝑫 ┤┤┤┤┤├├├├├├├├├├├├ ",
" ▞▚▙▞▚▞▚▙▞▚▞▙▚▞▞▚▞▙▚▞▞▚▞▞▚▞▞▞      नाम मेरा बब्बन बिल्लो ",
"लंड मेरा चप्पन किल्लो 💦🐱",
"जहा बोलो वहा खोद दु💅",
"तु क्या तेरा खानदान चोद् दु 💦",
" ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ए रंडी क्यू पड़ी है चक्र्र मे मा चुद जाएगी तेरी एक ᴛᴀᴋᴋʀ मे 🥀💅  ☺✷✵   ✷✵ ✶✵✱✵✷✵ ✷✵✽✯✵✽✽✵ ✽✵✽✵✽✷✯✽✯✷✯✷❃✵✸✭✬✩✫✣✰✮✶✯",
"🇦 🇧 🇧 🇺    🇦 🇦     🇬 🇾 🇪 🇪 🇪            《《《《《 𝙂𝙊𝘿𝘿𝙀𝙓 》》》》》》》》              𝑯𝑨𝑻𝑬𝑹𝑺 𝑲𝑰 𝑴𝑨𝑨 𝑲𝑰 𝑪𝑯𝑼𝑻 10000 𝑲𝑰 𝑺𝑷𝑬𝑬𝑫 ┤┤┤┤┤├├├├├├├├├├├├                 ▞▚▙▞▚▞▚▙▞▚▞▙▚▞▞▚▞▙▚▞▞▚▞▞▚▞▞▞      नाम मेरा बब्बन बिल्लो", 
"लंड मेरा चप्पन किल्लो 💦🐱",
"जहा बोलो वहा खोद दु💅",
"तु क्या तेरा खानदान चोद् दु 💦 ",                                  
"▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ए रंडी क्यू पड़ी है चक्र्र मे मा चुद जाएगी तेरी एक ᴛᴀᴋᴋʀ मे 🥀💅  ☺✷✵   ✷✵ ✶✵✱✵✷✵ ✷✵✽✯✵✽✽✵ ✽✵✽✵✽✷✯✽✯✷✯✷❃✵✸✭✬✩✫✣✰✮✶✯",
"🇦 🇧 🇧 🇺    🇦 🇦     🇬 🇾 🇪 🇪 🇪            《《《《《 𝙂𝙊𝘿𝘿𝙀𝙓 》》》》》》》》              𝑯𝑨𝑻𝑬𝑹𝑺 𝑲𝑰 𝑴𝑨𝑨 𝑲𝑰 𝑪𝑯𝑼𝑻 10000 𝑲𝑰 𝑺𝑷𝑬𝑬𝑫 ┤┤┤┤┤├├├├├├├├├├├├                 ▞▚▙▞▚▞▚▙▞▚▞▙▚▞▞▚▞▙▚▞▞▚▞▞▚▞▞▞      नाम मेरा बब्बन बिल्लो ",
"लंड मेरा चप्पन किल्लो 💦🐱",
"जहा बोलो वहा खोद दु💅",
"तु क्या तेरा खानदान चोद् दु 💦                                     ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ए रंडी क्यू पड़ी है चक्र्र मे मा चुद जाएगी तेरी एक ᴛᴀᴋᴋʀ मे 🥀💅  ☺✷✵   ✷✵ ✶✵✱✵✷✵ ✷✵✽✯✵✽✽✵ ✽✵✽✵✽✷✯✽✯✷✯✷❃✵✸✭✬✩✫✣✰✮✶✯",
"🇦 🇧 🇧 🇺    🇦 🇦     🇬 🇾 🇪 🇪 🇪            《《《《《 𝙂𝙊𝘿𝘿𝙀𝙓 》》》》》》》》              𝑯𝑨𝑻𝑬𝑹𝑺 𝑲𝑰 𝑴𝑨𝑨 𝑲𝑰 𝑪𝑯𝑼𝑻 10000 𝑲𝑰 𝑺𝑷𝑬𝑬𝑫 ┤┤┤┤┤├├├├├├├├├├├├                 ▞▚▙▞▚▞▚▙▞▚▞▙▚▞▞▚▞▙▚▞▞▚▞▞▚▞▞▞      नाम मेरा बब्बन बिल्लो ",
"लंड मेरा चप्पन किल्लो 💦🐱",
"जहा बोलो वहा खोद दु💅",
"तु क्या तेरा खानदान चोद् दु 💦                                     ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ए रंडी क्यू पड़ी है चक्र्र मे मा चुद जाएगी तेरी एक ᴛᴀᴋᴋʀ मे 🥀💅  ☺✷✵   ✷✵ ✶✵✱✵✷✵ ✷✵✽✯✵✽✽✵ ✽✵✽✵✽✷✯✽✯✷✯✷❃✵✸✭✬✩✫✣✰✮✶✯",
"🇦 🇧 🇧 🇺    🇦 🇦     🇬 🇾 🇪 🇪 🇪            《《《《《 𝙂𝙊𝘿𝘿𝙀𝙓 》》》》》》》》              𝑯𝑨𝑻𝑬𝑹𝑺 𝑲𝑰 𝑴𝑨𝑨 𝑲𝑰 𝑪𝑯𝑼𝑻 10000 𝑲𝑰 𝑺𝑷𝑬𝑬𝑫 ┤┤┤┤┤├├├├├├├├├├├├                 ▞▚▙▞▚▞▚▙▞▚▞▙▚▞▞▚▞▙▚▞▞▚▞▞▚▞▞▞      नाम मेरा बब्बन बिल्लो ",
"लंड मेरा चप्पन किल्लो 💦🐱"
"जहा बोलो वहा खोद दु💅",
"तु क्या तेरा खानदान चोद् दु 💦                                     ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ए रंडी क्यू पड़ी है चक्र्र मे मा चुद जाएगी तेरी एक ᴛᴀᴋᴋʀ मे 🥀💅  ☺✷✵   ✷✵ ✶✵✱✵✷✵ ✷✵✽✯✵✽✽✵ ✽✵✽✵✽✷✯✽✯✷✯✷❃✵✸✭✬✩✫✣✰✮✶✯",
"🇦 🇧 🇧 🇺    🇦 🇦     🇬 🇾 🇪 🇪 🇪            《《《《《 𝙂𝙊𝘿𝘿𝙀𝙓 》》》》》》》》              𝑯𝑨𝑻𝑬𝑹𝑺 𝑲𝑰 𝑴𝑨𝑨 𝑲𝑰 𝑪𝑯𝑼𝑻 10000 𝑲𝑰 𝑺𝑷𝑬𝑬𝑫 ┤┤┤┤┤├├├├├├├├├├├├                 ▞▚▙▞▚▞▚▙▞▚▞▙▚▞▞▚▞▙▚▞▞▚▞▞▚▞▞▞      नाम मेरा बब्बन बिल्लो ",
"लंड मेरा चप्पन किल्लो 💦🐱",
"जहा बोलो वहा खोद दु💅",
"तु क्या तेरा खानदान चोद् दु 💦                                     ▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄ए रंडी क्यू पड़ी है चक्र्र मे मा चुद जाएगी तेरी एक ᴛᴀᴋᴋʀ मे 🥀💅  ☺✷✵   ✷✵ ✶✵✱✵✷✵ ✷✵✽✯✵✽✽✵ ✽✵✽✵✽✷✯✽✯✷✯✷❃✵✸✭✬✩✫✣✰✮✶✯"
]

# =====================================
# SETTINGS
# =====================================

DELAY = 3
active_groups = set()


# =====================================
# AUTO MESSAGE SYSTEM
# =====================================

async def auto_messages(chat_id, context):

    while chat_id in active_groups:

        try:
            message = "\n".join(SENTENCES)

            await context.bot.send_message(
                chat_id=chat_id,
                text=message
            )

            await asyncio.sleep(DELAY)

        except Exception as e:
            print("Error:", e)
            active_groups.discard(chat_id)
            break


# =====================================
# START COMMAND
# =====================================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):

    chat_id = update.effective_chat.id

    if chat_id in active_groups:
        await update.message.reply_text(
            "Bot is already running!"
        )
        return

    active_groups.add(chat_id)

    await update.message.reply_text(
        "Auto messaging started!"
    )

    context.application.create_task(
        auto_messages(chat_id, context)
    )


# =====================================
# STOP COMMAND
# =====================================

async def stop(update: Update, context: ContextTypes.DEFAULT_TYPE):

    chat_id = update.effective_chat.id

    if chat_id in active_groups:
        active_groups.discard(chat_id)

        await update.message.reply_text(
            "Auto messaging stopped!"
        )
    else:
        await update.message.reply_text(
            "Bot is not running!"
        )


# =====================================
# MAIN
# =====================================

def main():

    if not BOT_TOKEN:
        raise ValueError("BOT_TOKEN environment variable missing!")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("stop", stop))

    print("Bot is running...")
    
    threading.Thread(

         target=run_web,
         daemon=True

    ).start()

    app.run_polling()


if __name__ == "__main__":
       main()
