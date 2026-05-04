import os
from telegram.ext import Updater, MessageHandler, Filters
from moviepy.editor import VideoFileClip, concatenate_videoclips

TOKEN = '8226761448:AAEGI4X5ym-JsgNjcvEEQsq2VDFbzk9Kack'

def do_recap(u, c):
    try:
        u.message.reply_text("✅ ဗီဒီယိုရပါပြီ။ Recap လုပ်နေပါတယ်...")
        v = c.bot.get_file(u.message.video.file_id)
        v.download('i.mp4')
        clip = VideoFileClip('i.mp4')
        d = int(clip.duration)
        clips = [clip.subclip(i, min(i+10, d)) for i in range(0, d, 180)]
        final = concatenate_videoclips(clips)
        final.write_videofile('o.mp4', codec="libx264")
        c.bot.send_video(chat_id=u.message.chat_id, video=open('o.mp4', 'rb'))
        clip.close()
        os.remove('i.mp4')
        os.remove('o.mp4')
    except Exception as e:
        u.message.reply_text(f"Error: {e}")

up = Updater(TOKEN, use_context=True)
up.dispatcher.add_handler(MessageHandler(Filters.video, do_recap))
up.start_polling()
up.idle()
