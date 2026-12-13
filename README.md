# Wolf Music Bot

سورس بوت موسيقى تيليجرام بلغة Python.

## المتطلبات
- Ubuntu 22.04/24.04 أو Debian حديث
- Python 3.12+
- FFmpeg
- Telegram Bot Token

## التنصيب على VPS

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip ffmpeg git
git clone https://github.com/QQQQQn0/jwjwu.git
cd jwjwu
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

## إعداد التوكن

لا تضع توكن البوت داخل GitHub. عيّنه في جلسة SSH قبل التشغيل:

```bash
export TELEGRAM_TOKEN="PUT_YOUR_BOT_TOKEN_HERE"
python Wolf_Source.py
```

## التشغيل بالخلفية عبر tmux

```bash
sudo apt install -y tmux
tmux new -s wolf
source venv/bin/activate
export TELEGRAM_TOKEN="PUT_YOUR_BOT_TOKEN_HERE"
python Wolf_Source.py
```

للخروج مع إبقاء البوت يعمل: اضغط `Ctrl+B` ثم `D`.
للعودة للجلسة: `tmux attach -t wolf`.

> ملاحظة: تم تعديل قراءة توكن البوت لتكون من متغير البيئة `TELEGRAM_TOKEN` بدلاً من قيمة ثابتة داخل الملف. راجع إعدادات المطور والمعرّفات والروابط داخل السورس قبل التشغيل.
