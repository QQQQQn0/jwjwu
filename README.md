# Wolf Music Bot

سورس بوت موسيقى تيليجرام بلغة Python.

## المتطلبات
- Ubuntu 22.04/24.04 أو Debian حديث
- Python 3.12+
- FFmpeg
- حساب Telegram Bot من @BotFather
- بيانات Telegram API من https://my.telegram.org إذا تريد تشغيل حساب المساعد والاتصال الصوتي

## التنصيب

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip ffmpeg git
git clone https://github.com/QQQQQn0/jwjwu.git
cd jwjwu
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
cp .env.example .env
chmod 600 .env
nano .env
```

## إعداد بياناتك

افتح ملف `.env` وضع بياناتك أنت فقط:

- `TELEGRAM_TOKEN`: توكن البوت الذي أنشأته من @BotFather.
- `TELETHON_API_ID` و`TELETHON_API_HASH`: بيانات تطبيقك من my.telegram.org. مطلوبة لميزات حساب المساعد والاتصال الصوتي.
- مفاتيح الخدمات الأخرى اختيارية، حسب الميزات التي تريد استخدامها.

لا ترسل هذه البيانات لأي شخص، ولا ترفع ملف `.env` أو ملفات الجلسات أو الكوكيز إلى GitHub. ملف `.env.example` مجرد نموذج بلا أسرار.

## التشغيل

```bash
source venv/bin/activate
python Wolf_Source.py
```

## التشغيل بالخلفية عبر tmux

```bash
sudo apt install -y tmux
tmux new -s wolf
cd ~/jwjwu
source venv/bin/activate
python Wolf_Source.py
```

للخروج مع إبقاء البوت يعمل: اضغط `Ctrl+B` ثم `D`.
للعودة للجلسة: `tmux attach -t wolf`.

> كل مشتري يجب أن يستخدم توكن البوت وبيانات Telegram API الخاصة به، وأن ينشئ جلسة حساب مساعد خاصة به من داخل البوت عند الحاجة. لا تستخدم بيانات البائع أو ملفات جلساته.
