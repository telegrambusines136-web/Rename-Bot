from pyrogram import Client, filters
import os

API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
BOT_TOKEN = os.getenv("BOT_TOKEN")

app = Client(
    "RenameBot",
    api_id=API_ID,
    api_hash=API_HASH,
    bot_token=BOT_TOKEN
)

# ተጠቃሚ የላከውን ፋይል ለጊዜው ለማስቀመጥ
user_files = {}

@app.on_message(filters.command("start"))
async def start(client, message):
    await message.reply_text(
        "👋 እንኳን ደህና መጡ!\n\n"
        "📁 ፋይል ላኩልኝ፣ ከዚያ አዲሱን ስም እጠይቃችኋለሁ።"
    )

@app.on_message(filters.document)
async def get_file(client, message):
    user_files[message.from_user.id] = message.document.file_id
    await message.reply_text("📝 አዲሱን የፋይሉን ስም ይላኩ (ለምሳሌ: movie.mp4)")

app.run()
