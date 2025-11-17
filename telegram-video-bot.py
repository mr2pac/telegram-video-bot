import os
import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
import yt_dlp

# قراءة توكن البوت من Environment Variable
BOT_TOKEN = os.getenv("BOT_TOKEN")

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

async def download_video(url):
    attempts = 5
    for attempt in range(attempts):
        try:
            ydl_opts = {
                "format": "best",
                "noplaylist": True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                return info.get("url")
        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            await asyncio.sleep(2)
    return None

@dp.message(Command("start"))
async def start(message: types.Message):
    await message.answer("أرسل لي أي رابط فيديو وسأقوم بتحميله لك 🔥")

@dp.message()
async def downloader(message: types.Message):
    url = message.text.strip()
    await message.answer("جاري التحميل... ⏳")
    video_url = await download_video(url)
    if video_url:
        await message.answer_video(video_url)
    else:
        await message.answer("فشل التحميل بعد 5 محاولات ❌")

async def main():
    await dp.start_polling(bot)

asyncio.run(main())
