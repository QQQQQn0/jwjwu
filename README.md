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

## إعداد بيانات المشتري

عدّل ملف `.env` وضع بياناتك أنت فقط:

- `TELEGRAM_TOKEN`: توكن البوت من @BotFather.
- `DEVELOPER_IDS`: رقم حسابك الرقمي في تيليجرام، ويمكن وضع أكثر من رقم مفصول بفاصلة. هذا يحدد من يملك صلاحية الإدارة ويتلقى إشعارات البوت.
- `TELETHON_API_ID` و`TELETHON_API_HASH`: بيانات تطبيقك من my.telegram.org. مطلوبة فقط لميزات حساب المساعد والاتصال الصوتي.
- متغيرات الهوية مثل `BOT_DISPLAY_NAME` و`DEVELOPER_NAME` و`DEVELOPER_USERNAME` والروابط والصور (`WELCOME_IMAGE_URL` و`DEVELOPER_PHOTO_URL` و`OWNER_PHOTO_URL`) اختيارية.
- مفاتيح الخدمات الأخرى اختيارية حسب الميزات التي تريد استخدامها.

إذا لم تضبط بيانات Telethon، يظل تشغيل البوت الأساسي متاحاً، لكن تسجيل حساب المساعد والاتصال الصوتي لن يعمل حتى تضيف بياناتك.

## تنزيل يوتيوب والكوكيز

- إذا لم تضع ملف كوكيز خاصاً بك، يحاول البوت التنزيل بدون كوكيز؛ ولا تحتاج إلى إضافته إذا نجح التنزيل.
- إذا رفض YouTube بعض الطلبات بسبب الحماية، يمكن للمشغّل اختيارياً وضع ملف كوكيز خاص به باسم `youtube_cookies.txt` بجانب ملف البوت.
- لا توجد كوكيز تسجيل دخول مرفقة مع السورس. ملف `youtube_cookies.txt.example` نموذج توضيحي فارغ فقط.
- ملفات الكوكيز الفعلية مستثناة من Git عبر `.gitignore` حتى لا تُرفع بالخطأ.

لا ترسل توكناتك أو ملفات الجلسات أو الكوكيز لأي شخص، ولا ترفعها إلى GitHub. لا تستخدم كوكيز شخص آخر.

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

> كل مشتري يستخدم توكن البوت وبيانات Telegram API الخاصة به، وينشئ جلسة حساب مساعد خاصة به عند الحاجة. لا تستخدم بيانات البائع أو ملفات جلساته.
