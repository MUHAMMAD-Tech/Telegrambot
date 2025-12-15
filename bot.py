import os
from telegram import Update
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
import yt_dlp

BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN topilmadi")

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def download_video(url):
    ydl_opts = {
        'format': 'bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'outtmpl': f'{DOWNLOAD_DIR}/%(id)s.%(ext)s',
        'quiet': True,
        'no_warnings': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        file_path = ydl.prepare_filename(info)
        if file_path.endswith('.webm'):
            file_path = file_path.replace('.webm', '.mp4')
    return file_path

def start(update: Update, context):
    update.message.reply_text("Salom! Instagram yoki YouTube link yuboring.")

def handle_message(update: Update, context):
    url = update.message.text
    update.message.reply_text("⏳ Yuklanmoqda...")

    try:
        video = download_video(url)
        with open(video, 'rb') as f:
            update.message.reply_video(f, supports_streaming=True)
        os.remove(video)
    except Exception:
        update.message.reply_text("❌ Yuklab bo‘lmadi")

def main():
    updater = Updater(BOT_TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(MessageHandler(Filters.text & ~Filters.command, handle_message))

    updater.start_polling()
    updater.idle()

if __name__ == "__main__":
    main()
