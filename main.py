import os
from javascript import require, On, AsyncTask
from flask import Flask
from threading import Thread

# 1. إعدادات البوت
mineflayer = require('mineflayer')

# معلومات سيرفرك (رابط أترنوس الرسمي)
SERVER_HOST = "Absemtr.aternos.me" # هذا هو الرابط الصحيح لسيرفرك
SERVER_PORT = 25565
BOT_NAME = "Bot_Abbas"

# 2. إنشاء البوت
bot = mineflayer.createBot({
    'host': SERVER_HOST,
    'port': SERVER_PORT,
    'username': BOT_NAME,
    'version': False
})

# 3. إبقاء البوت متصل (Anti-Kick)
@On(bot, 'spawn')
def handle_spawn(*args):
    print(f"[{BOT_NAME}] دخلت للسيرفر!")
    start_movement()

@AsyncTask(start=False)
def start_movement():
    while True:
        bot.setControlState('jump', True)
        bot.setControlState('forward', True)
        import time; time.sleep(1)
        bot.setControlState('jump', False)
        bot.setControlState('forward', False)
        import time; time.sleep(60) # يتحرك كل دقيقة

# 4. جزء الـ Web Server (ضروري جداً عشان Render ما يطفي البوت)
app = Flask('')

@app.route('/')
def home():
    return "Bot is running 24/7!"

def run_web():
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 8080)))

# تشغيل الـ Web Server في الخلفية
t = Thread(target=run_web)
t.start()