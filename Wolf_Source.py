# ================================================
# 3MH TECHNOLOGIES
# Telegram: t.me/j49_c
# Website : 3mh.pages.dev
# ================================================
import requests
import json
import html as _html
import telebot
import re
import time
import threading
import asyncio
import subprocess
import sys
import logging
import traceback
import shutil
import hashlib
import queue
import csv
import io
import unicodedata
import string
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
import glob
logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s', datefmt='%Y-%m-%d %H:%M:%S', handlers=[logging.StreamHandler(sys.stdout)])
logging.getLogger('urllib3').setLevel(logging.WARNING)
logging.getLogger('requests').setLevel(logging.WARNING)
logger = logging.getLogger('BOT')
telebot_logger = logging.getLogger('TeleBot')
telebot_logger.setLevel(logging.WARNING)
ERROR_LOG_BUFFER = []
_ERROR_LOG_MAX = 20

def log_cmd(msg, extra=''):
    user = f'{msg.from_user.first_name}({msg.from_user.id})' if msg.from_user else '?'
    chat = f"{msg.chat.title or 'PM'}({msg.chat.id})"
    text = _redact_sensitive((msg.text or '')[:80])
    logger.info(f'CMD | {user} | {chat} | {repr(text)} {extra}')

def log_cb(call, extra=''):
    user = f'{call.from_user.first_name}({call.from_user.id})' if call.from_user else '?'
    logger.info(f'CB  | {user} | data={repr(call.data)} {extra}')

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _redact_sensitive(value):
    text = str(value)
    text = re.sub('\\b\\d{6,12}:[A-Za-z0-9_-]{30,}\\b', '[REDACTED_BOT_TOKEN]', text)
    for name in ('TELEGRAM_TOKEN', 'TELETHON_API_HASH', 'GOOGLE_API_KEY', 'GEMINI_API_KEY', 'PEXELS_API_KEY', 'PIXABAY_API_KEY'):
        secret = globals().get(name) or os.environ.get(name)
        if isinstance(secret, str) and len(secret) >= 8:
            text = text.replace(secret, '[REDACTED_SECRET]')
    return text

def log_err(where, e):
    logger.error('ERROR in [%s]: %s', where, _redact_sensitive(e))
    logger.error('%s', _redact_sensitive(traceback.format_exc()))
    try:
        ts = time.strftime('%Y-%m-%d %H:%M:%S')
        ERROR_LOG_BUFFER.append(f'[{ts}] {where}: {_redact_sensitive(e)}')
        if len(ERROR_LOG_BUFFER) > _ERROR_LOG_MAX:
            del ERROR_LOG_BUFFER[0:len(ERROR_LOG_BUFFER) - _ERROR_LOG_MAX]
    except Exception:
        pass
try:
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    import pytgcalls as _ptc_mod
    logger.info(f'✅ py-tgcalls v{_ptc_mod.__version__} جاهزة — ميزة تشغيل الأغاني/الفيديو في الاتصال مفعّلة')
except Exception as _ptc_err:
    logger.warning(f"⚠️ py-tgcalls غير متاحة — ميزة 'شغل' في الاتصال معطلة ({_ptc_err}). ثبّتها بـ: pip install py-tgcalls")
from telebot import types, util as telebot_util
import os
from datetime import datetime
import pytz
import random
import urllib.parse
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
os.chdir(BASE_DIR)
try:
    from dotenv import load_dotenv
    load_dotenv(os.path.join(BASE_DIR, '.env'))
except ImportError:
    logger.warning('python-dotenv is not installed; .env file will not be loaded')
TELEGRAM_TOKEN = os.environ.get('TELEGRAM_TOKEN', '').strip()
if not TELEGRAM_TOKEN:
    raise RuntimeError('TELEGRAM_TOKEN is required; set it before starting the bot')
OFFICIAL_BOT_USERNAME = os.environ.get('OFFICIAL_BOT_USERNAME', '').strip()
DEVELOPER_NAME = os.environ.get('DEVELOPER_NAME', 'صاحب البوت').strip()
DEVELOPER_USERNAME = os.environ.get('DEVELOPER_USERNAME', '').strip().lstrip('@')
DEVELOPER_URL = os.environ.get('DEVELOPER_URL', '').strip()
SOURCE_CHANNEL_URL = os.environ.get('SOURCE_CHANNEL_URL', '').strip()
BUY_BOT_URL = os.environ.get('BUY_BOT_URL', '').strip()
WELCOME_IMAGE_URL = os.environ.get('WELCOME_IMAGE_URL', '').strip()
BOT_DISPLAY_NAME = os.environ.get('BOT_DISPLAY_NAME', 'Wolf Music').strip()
DEVELOPER_PHOTO_URL = os.environ.get('DEVELOPER_PHOTO_URL', '').strip()
_DEVELOPER_IDS_RAW = os.environ.get('DEVELOPER_IDS', '').strip()
try:
    DEVELOPER_IDS = [int(x.strip()) for x in _DEVELOPER_IDS_RAW.split(',') if x.strip()]
except ValueError as _dev_ids_error:
    raise RuntimeError('DEVELOPER_IDS must be comma-separated Telegram numeric user IDs') from _dev_ids_error
ENABLE_RICH_MESSAGES = True
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '').strip()
PIXABAY_API_KEY = os.environ.get('PIXABAY_API_KEY', '').strip()
logger.info('PIXABAY_API_KEY: %s', '✅ متظبط (%d حرف)' % len(PIXABAY_API_KEY) if PIXABAY_API_KEY else '❌ فاضي — فيديوهات Pixabay مش هتشتغل')

def _normalize_tg_username_url(raw: str, fallback_url: str) -> str:
    if not raw:
        return fallback_url
    val = raw.strip()
    changed = True
    while changed:
        changed = False
        for prefix in ('https://', 'http://'):
            if val.startswith(prefix):
                val = val[len(prefix):]
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                changed = True
        if val.startswith('t.me/'):
            val = val[len('t.me/'):]
            changed = True
        stripped = val.lstrip('@').strip('/')
        if stripped != val:
            val = stripped
            changed = True
    if not val:
        return fallback_url
    return f'https://t.me/{val}'
OWNER_NAME = os.environ.get('OWNER_NAME', 'صاحب البوت').strip()
OWNER_USERNAME = os.environ.get('OWNER_USERNAME', '').strip().lstrip('@')
OWNER_BIO = os.environ.get('OWNER_BIO', '').strip()
OWNER_CONTACT_URL = os.environ.get('OWNER_CONTACT_URL', '').strip() or (f'https://t.me/{OWNER_USERNAME}' if OWNER_USERNAME else '')
OWNER_PHOTO_URL = os.environ.get('OWNER_PHOTO_URL', os.path.join(BASE_DIR, 'owner_photo.jpg'))
GOOGLE_API_KEY = os.environ.get('GOOGLE_API_KEY', '').strip()
TELETHON_API_ID = int(os.environ.get('TELETHON_API_ID', '').strip() or 0)
TELETHON_API_HASH = os.environ.get('TELETHON_API_HASH', '').strip()

def _require_telethon_config():
    if TELETHON_API_ID <= 0 or not TELETHON_API_HASH:
        raise RuntimeError('ميزة حساب المساعد تحتاج TELETHON_API_ID و TELETHON_API_HASH الخاصين بك في ملف .env')
ADMIN_DATA_FILE = os.path.join(BASE_DIR, 'admin_panel_data.json')
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
SESSION_DATA_FILE = os.path.join(BASE_DIR, 'session_data.json')
YOUTUBE_COOKIES_FILE = os.environ.get('YOUTUBE_COOKIES_FILE', os.path.join(BASE_DIR, 'youtube_cookies.txt'))
CHILD_CONFIG_FILE = os.environ.get('CHILD_CONFIG_FILE')
IS_CHILD_BOT = bool(CHILD_CONFIG_FILE)
if CHILD_CONFIG_FILE and os.path.exists(CHILD_CONFIG_FILE):
    try:
        with open(CHILD_CONFIG_FILE, 'r', encoding='utf-8') as _f:
            _child_cfg = json.load(_f)
        TELEGRAM_TOKEN = _child_cfg.get('token', TELEGRAM_TOKEN)
        DEVELOPER_IDS = _child_cfg.get('developer_ids', DEVELOPER_IDS)
        if _child_cfg.get('api_id'):
            TELETHON_API_ID = int(_child_cfg['api_id'])
        if _child_cfg.get('api_hash'):
            TELETHON_API_HASH = _child_cfg['api_hash']
        ADMIN_DATA_FILE = _child_cfg.get('admin_data_file', ADMIN_DATA_FILE)
        SESSION_DATA_FILE = _child_cfg.get('session_data_file', SESSION_DATA_FILE)
        ident0 = _child_cfg.get('bot_identity') or {}
        BOT_DISPLAY_NAME = ident0.get('name') or BOT_DISPLAY_NAME
        DEVELOPER_NAME = ident0.get('dev_name') or ident0.get('developer') or DEVELOPER_NAME
        DEVELOPER_USERNAME = ident0.get('developer') or DEVELOPER_USERNAME
        DEVELOPER_URL = _normalize_tg_username_url(ident0.get('developer_url') or DEVELOPER_USERNAME, DEVELOPER_URL)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        SOURCE_CHANNEL_URL = ident0.get('channel') or SOURCE_CHANNEL_URL
        BUY_BOT_URL = ident0.get('buy_link') or BUY_BOT_URL
        WELCOME_IMAGE_URL = ident0.get('photo') or WELCOME_IMAGE_URL
        DEVELOPER_PHOTO_URL = ident0.get('dev_photo') or DEVELOPER_PHOTO_URL
        print(f'🤖 شغّال كبوت فرعي مستقل — الهوية: {BOT_DISPLAY_NAME}')
    except Exception as _e:
        print(f'⚠️ فشل تحميل إعدادات البوت الفرعي: {_e}')
bot = telebot.TeleBot(TELEGRAM_TOKEN)
try:
    BOT_USERNAME = bot.get_me().username
except Exception:
    BOT_USERNAME = OFFICIAL_BOT_USERNAME
EGYPT_TZ = pytz.timezone('Africa/Cairo')
SEP = ''
_ADMIN_COMMAND_PREFIXES = ('شغل ', 'يوت ', 'اوامر', 'الأوامر', 'اوامر الادمن', 'أوامر ميوزك', 'اوامر الحمايه', 'حظر', 'الغاء حظر', 'إلغاء حظر', 'كتم', 'الغاء كتم', 'إلغاء كتم', 'تقييد', 'الغاء تقييد', 'طرد', 'رفع مشرف', 'تنزيل مشرف', 'مسح', 'تثبيت', 'فض تثبيت', 'قفل', 'فتح', 'تحذير', 'التحذيرات', 'تفعيل ', 'تعطيل ', 'الغاء ', 'اضف ', 'حذف ', 'تعيين لقب ', 'حذف لقب', 'ترقيه ', 'عزل ', 'رابط المجموعة', 'رابط المجموعه', 'رابط الجروب', 'انطقي ', 'وش يقول؟ ', 'معلومات', 'الجروب', 'المجموعه', 'المشرفين', 'البوتات', 'صلاحياتي', 'صلاحيات', 'رتبتي', 'رتبي', 'لقبي', 'ايدي', 'الايدي', 'معرفي', 'الساعه', 'الساعة', 'ساعه', 'ساعة', 'الوقت', 'التاريخ', 'قوانين', 'تفعيل البوت الحارس', 'تعطيل البوت الحارس', 'رابط المجموعة', 'المحظورين', 'المكتومين', 'المطرودين', 'مسح المطرودين', 'مسح كل المطرودين', 'شغل', 'يوت', 'تشغيل فيديو ')

def _is_group_command_text(text):
    if not text:
        return False
    value = text.strip()
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return value.startswith('/') or any((value == x.strip() or value.startswith(x) for x in _ADMIN_COMMAND_PREFIXES))

# عدّاد دائم لرسائل كل مستخدم؛ يبدأ من تثبيت هذا التحديث.
@bot.message_handler(func=lambda m: bool(getattr(m, 'from_user', None)) and not getattr(m.from_user, 'is_bot', False),
                     content_types=['text', 'audio', 'document', 'photo', 'sticker', 'video', 'video_note', 'voice', 'contact', 'location', 'venue', 'animation', 'dice', 'game', 'poll'])
def _track_user_message_count(msg):
    try:
        uid = str(msg.from_user.id)
        def _inc(data):
            counts = data.setdefault('user_message_counts', {})
            try:
                counts[uid] = int(counts.get(uid, 0)) + 1
            except (TypeError, ValueError):
                counts[uid] = 1
        update_admin_data(_inc)
    except Exception as exc:
        logger.warning('MESSAGE_COUNT | تعذر تحديث عداد الرسائل: %s', exc)
    from telebot.handler_backends import ContinueHandling
    return ContinueHandling()

@bot.message_handler(func=lambda m: bool(m.text) and m.chat.type in ('group', 'supergroup') and _is_group_command_text(m.text), content_types=['text'])
def _admin_gate_for_group_commands(msg):
    public_music = re.match('^/?(?:يوت|يوتيوب|شغل|تشغيل|فيديو|تشغيل_فيديو|تحميل\\s+تيك\\s*توك)(?:@[A-Za-z0-9_]+)?(?:\\s|$)', (msg.text or '').strip(), re.I)
    public_profile = (msg.text or '').strip() in ('ا', 'ايدي', 'الايدي', 'معرفي', 'آيدي', 'ص', 'صورتي')
    if public_music or public_profile:
        from telebot.handler_backends import ContinueHandling
        return ContinueHandling()
    if is_developer(msg.from_user.id) or is_chat_admin(msg.chat.id, msg.from_user.id):
        from telebot.handler_backends import ContinueHandling
        return ContinueHandling()
    return

@bot.message_handler(func=lambda m: m.chat.type == 'private' and m.from_user and (m.from_user.id in ADMIN_STATE) and is_developer(m.from_user.id) and (not (m.text and m.text.startswith('/'))), content_types=['text', 'photo', 'video', 'document', 'audio'])
def handle_admin_state_input(message):
    uid = message.from_user.id
    state = ADMIN_STATE.get(uid)
    logger.info('ADMIN_STATE | uid=%s action=%s (message body omitted)', uid, state.get('action') if state else 'NONE')
    if not state:
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    action = state['action']
    if action == 'assistant_phone_pending':
        reply_rich_text(message, f'{ce('loading')} *لسه بنستنى رد تيليجرام على الرقم اللي بعتّه، استنى شوية\\.*', parse_mode='MarkdownV2')
        return
    if action == 'set_bot_photo':
        if not message.photo:
            reply_rich_text(message, f'{ce('warn')} *ابعت صورة \\(مش ملف/نص\\)\\.*', parse_mode='MarkdownV2')
            return
        global WELCOME_IMAGE_URL
        WELCOME_IMAGE_URL = message.photo[-1].file_id

        def _upd_photo(dd):
            ident = dd.get('bot_identity') or {}
            ident['photo'] = WELCOME_IMAGE_URL
            dd['bot_identity'] = ident
        update_admin_data(_upd_photo)
        reply_rich_text(message, f'\n{ce('check')} *تم تعيين صورة البوت بنجاح\\!*\n{ce('bulb')} *هتظهر في رسالة الترحيب \\(/start\\) وفي رد أمر 《السورس》*\n', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'restore_session':
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        ok, err = _try_restore_session_from_message(message)
        if ok:
            reply_rich_text(message, f'\n{ce('check')} *تم استعادة جلسة المساعد بنجاح\\!* {ce('robot')}\n\n{ce('bolt')} *الحساب المساعد جاهز لتشغيل الأغاني في الاتصال*\n', parse_mode='MarkdownV2')
            ADMIN_STATE.pop(uid, None)
        else:
            reply_rich_text(message, f'{ce('ban_on')} *فشلت الاستعادة:* `{esc(err)}`', parse_mode='MarkdownV2')
        return
    if action == 'youtube_cookies':
        if not message.document:
            reply_rich_text(message, f'{ce('warn')} *ابعت ملف Cookies كملف* `.txt` *وليس كنص داخل الرسالة*. ', parse_mode='MarkdownV2')
            return
        filename = message.document.file_name or ''
        if not filename.lower().endswith('.txt'):
            reply_rich_text(message, f'{ce('warn')} *لازم يكون امتداد الملف* `.txt`\\.', parse_mode='MarkdownV2')
            return
        try:
            file_info = bot.get_file(message.document.file_id)
            raw = bot.download_file(file_info.file_path)
            if len(raw) > 2 * 1024 * 1024:
                raise ValueError('حجم ملف Cookies أكبر من 2MB')
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            decoded = raw.decode('utf-8-sig', errors='strict')
            stripped = decoded.lstrip()
            if stripped.startswith('['):
                browser_cookies = json.loads(decoded)
                if not isinstance(browser_cookies, list):
                    raise ValueError('صيغة JSON غير صحيحة')
                lines = ['# Netscape HTTP Cookie File']
                for cookie in browser_cookies:
                    domain = str(cookie.get('domain', '')).strip()
                    name = str(cookie.get('name', ''))
                    value = str(cookie.get('value', ''))
                    if not domain or not name:
                        continue
                    subdomains = 'FALSE' if cookie.get('hostOnly', False) else 'TRUE'
                    cookie_path = str(cookie.get('path') or '/')
                    secure = 'TRUE' if cookie.get('secure', False) else 'FALSE'
                    expiry = cookie.get('expirationDate', cookie.get('expires', 0)) or 0
                    try:
                        expiry = str(int(float(expiry)))
                    except (TypeError, ValueError):
                        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                        expiry = '0'
                    lines.append('\t'.join([domain, subdomains, cookie_path, secure, expiry, name, value]))
                decoded = '\n'.join(lines) + '\n'
            elif '# Netscape HTTP Cookie File' not in decoded and 'youtube.com' not in decoded:
                raise ValueError('الملف ليس Cookies بصيغة Netscape أو JSON معروفة')
            with open(YOUTUBE_COOKIES_FILE, 'w', encoding='utf-8') as cookies_file:
                cookies_file.write(decoded)
            os.chmod(YOUTUBE_COOKIES_FILE, 384)
            reply_rich_text(message, f'{ce('check')} *تم حفظ Cookies بنجاح وسيتم استخدامها في تحميل الأغاني*\\.', parse_mode='MarkdownV2')
            ADMIN_STATE.pop(uid, None)
        except Exception as e:
            log_err('youtube_cookies_upload', e)
            reply_rich_text(message, f'{ce('ban_on')} *فشل حفظ Cookies:* `{esc(str(e))}`', parse_mode='MarkdownV2')
        return
    if action == 'fs_add_link':
        if not message.text or not message.text.strip():
            reply_rich_text(message, f'{ce('warn')} *ابعت رابط الزرار أو يوزر القناة\\.*', parse_mode='MarkdownV2')
            return
        raw = message.text.strip()
        btn = {}
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if raw.startswith('@'):
            username = raw
            try:
                chat = bot.get_chat(username)
                title = chat.title
            except Exception:
                title = None
            btn['username'] = username
            btn['title'] = title or username
        elif raw.lstrip('-').isdigit():
            chat_id_val = int(raw)
            title = None
            try:
                chat = bot.get_chat(chat_id_val)
                title = chat.title
            except Exception:
                pass
            btn['chat_id'] = chat_id_val
            btn['title'] = title or raw
        else:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            btn['url'] = raw
            try:
                from urllib.parse import urlparse
                host = urlparse(raw).netloc or raw
            except Exception:
                host = raw
            btn['title'] = host
        btn['style'] = 'success'
        # لا نضيف قناة اشتراك إلا بعد التأكد أن البوت نفسه مشرف فيها؛
        # وإلا ستفشل getChatMember لكل المستخدمين وتظهر لهم رسالة اشتراك متكررة.
        if btn.get('username') or btn.get('chat_id'):
            target = btn.get('username') or btn.get('chat_id')
            try:
                bot_member = bot.get_chat_member(target, bot.get_me().id)
                if getattr(bot_member, 'status', '') not in ('administrator', 'creator'):
                    raise RuntimeError('البوت ليس مشرفًا في القناة')
            except Exception as e:
                reply_rich_text(message, f'{ce('warn')} *ما كدرت أضيف القناة للاشتراك الإجباري\\.*\n{ce('bulb')} أضف البوت مشرفًا بالقناة، وتأكد أن اليوزر أو الآيدي صحيح، وبعدها أعد الإضافة\\.', parse_mode='MarkdownV2')
                log_err('force_sub_add_channel', e)
                ADMIN_STATE.pop(uid, None)
                return
        d = load_admin_data()
        if btn.get('username') and any((c.get('username') == btn['username'] for c in d['force_channels'])):
            reply_rich_text(message, f'{ce('warn')} *القناة ده موجودة فعلاً\\.*', parse_mode='MarkdownV2')
            ADMIN_STATE.pop(uid, None)
            return
        if btn.get('chat_id') and any((c.get('chat_id') == btn['chat_id'] for c in d['force_channels'])):
            reply_rich_text(message, f'{ce('warn')} *القناة ده موجودة فعلاً\\.*', parse_mode='MarkdownV2')
            ADMIN_STATE.pop(uid, None)
            return
        d['force_channels'].append({'title': btn.get('title', 'زرار جديد'), 'username': btn.get('username'), 'chat_id': btn.get('chat_id'), 'url': btn.get('url'), 'style': btn.get('style', 'success')})
        save_admin_data(d)
        reply_rich_text(message, f'{ce('check')} *تمت إضافة* {esc(btn.get('title', ''))} *بنجاح\\!* {ce('party')}', parse_mode='MarkdownV2')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'fs_remove':
        if not message.text:
            return
        ref = message.text.strip()
        ref_id = int(ref) if ref.lstrip('-').isdigit() else None
        d = load_admin_data()
        before = len(d['force_channels'])
        d['force_channels'] = [c for c in d['force_channels'] if c.get('username') != ref and c.get('url') != ref and (ref_id is None or c.get('chat_id') != ref_id)]
        save_admin_data(d)
        if len(d['force_channels']) < before:
            reply_rich_text(message, f'{ce('check')} *تم حذف الزرار بنجاح\\.*', parse_mode='MarkdownV2')
        else:
            reply_rich_text(message, f'{ce('warn')} *مفيش زرار بهذا اليوزر/الرابط\\.*', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'inline_reply_trigger':
        if not message.text or not message.text.strip():
            reply_rich_text(message, f'{ce('warn')} *ابعت الكلمة اللي هيترد عليها البوت\\.*', parse_mode='MarkdownV2')
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            return
        trigger = message.text.strip()
        ADMIN_STATE[uid] = {'action': 'inline_reply_photo', 'trigger': trigger, 'data': {}, 'chat_id': state.get('chat_id')}
        reply_rich_text(message, f'\n{ce('tape')} *الخطوة ٢ — ابعت صورة تتحط مع الرد*\n{ce('bulb')} *أو اكتب* `تخطي` *لو مش عايز صورة*\n', parse_mode='MarkdownV2')
        return
    if action == 'inline_reply_photo':
        data = state.get('data', {})
        if message.photo:
            data['photo'] = message.photo[-1].file_id
        elif message.text and message.text.strip() == 'تخطي':
            pass
        else:
            reply_rich_text(message, f'{ce('warn')} *ابعت صورة أو اكتب* `تخطي`\\.', parse_mode='MarkdownV2')
            return
        ADMIN_STATE[uid] = {'action': 'inline_reply_color', 'trigger': state['trigger'], 'data': data, 'chat_id': state.get('chat_id')}
        mk = types.InlineKeyboardMarkup(row_width=1)
        mk.row(types.InlineKeyboardButton(text='أزرق', callback_data='irclr_primary', style='primary'))
        mk.row(types.InlineKeyboardButton(text='أحمر', callback_data='irclr_danger', style='danger'))
        mk.row(types.InlineKeyboardButton(text='أخضر', callback_data='irclr_success', style='success'))
        reply_rich_text(message, f'\n{ce('sparkles')} *الخطوة ٣ — اختار لون الزرار \\(Inline Keyboard Button\\)*\n', reply_markup=mk, parse_mode='MarkdownV2')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    if action == 'inline_reply_button':
        data = state.get('data', {})
        if message.text and message.text.strip() == 'تخطي':
            pass
        else:
            raw = (message.text or '').strip()
            sep = ' - ' if ' - ' in raw else '-' if '-' in raw else None
            if not sep:
                reply_rich_text(message, f'{ce('triangle')} *الصيغة:* `اسم الزرار - https://...` *أو اكتب* `تخطي`\\.', parse_mode='MarkdownV2')
                return
            label, url = raw.split(sep, 1)
            label, url = (label.strip(), url.strip())
            if not label or not url:
                reply_rich_text(message, f'{ce('triangle')} *الصيغة:* `اسم الزرار - https://...` *أو اكتب* `تخطي`\\.', parse_mode='MarkdownV2')
                return
            data['button_text'] = label
            data['button_url'] = url
        ADMIN_STATE[uid] = {'action': 'inline_reply_text', 'trigger': state['trigger'], 'data': data, 'chat_id': state.get('chat_id')}
        reply_rich_text(message, f'\n{ce('chat')} *الخطوة ٥ — اكتب نص الرد*\n\n{ce('bulb')} *يدعم تنسيق HTML كامل:* `<b>غامق</b>` *،* `<i>مائل</i>` *،* `<a href="...">رابط</a>`\n', parse_mode='MarkdownV2')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    if action == 'inline_reply_text':
        response_html = getattr(message, 'html_text', None) or message.text
        if not response_html:
            reply_rich_text(message, f'{ce('warn')} *ابعت نص الرد\\.*', parse_mode='MarkdownV2')
            return
        trigger = state['trigger']
        data = state.get('data', {})
        data['response'] = response_html
        target_chat_id = str(state.get('chat_id') or message.chat.id)

        def _upd(d):
            d.setdefault('inline_replies', {}).setdefault(target_chat_id, {})[trigger] = data
        update_admin_data(_upd)
        reply_rich_text(message, f'{ce('check')} *تم إضافة الرد الإنلاين على:* {esc(trigger)} {ce('target')}', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'bcast_all':
        d = load_admin_data()
        users = d['users']
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        ok, fail = (0, 0)
        reply_rich_text(message, f'{ce('loading')} *جاري الإذاعة لـ {len(users)} مستخدم\\.\\.\\.*', parse_mode='MarkdownV2')
        for u in users:
            try:
                bot.copy_message(u, message.chat.id, message.message_id)
                ok += 1
            except Exception:
                fail += 1
            time.sleep(0.05)
        send_rich_text(message.chat.id, f'{ce('check')} *تمت الإذاعة\\!*\n{ce('medal')} *نجحت:* {ok}\n{ce('ban_on')} *فشلت:* {fail}', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'bcast_groups':
        d = load_admin_data()
        groups = list(d['groups'].keys())
        ok, fail = (0, 0)
        reply_rich_text(message, f'{ce('loading')} *جاري الإذاعة لـ {len(groups)} جروب\\.\\.\\.*', parse_mode='MarkdownV2')
        for gid in groups:
            try:
                bot.copy_message(int(gid), message.chat.id, message.message_id)
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                ok += 1
            except Exception:
                fail += 1
            time.sleep(0.05)
        send_rich_text(message.chat.id, f'{ce('check')} *تمت الإذاعة\\!*\n{ce('medal')} *نجحت:* {ok}\n{ce('ban_on')} *فشلت:* {fail}', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'bcast_voice':
        d = load_admin_data()
        groups = list(d['groups'].keys())
        ok, fail = (0, 0)
        reply_rich_text(message, f'{ce('loading')} *جاري الإذاعة الصوتية لـ {len(groups)} جروب\\.\\.\\.*', parse_mode='MarkdownV2')
        for gid in groups:
            try:
                bot.copy_message(int(gid), message.chat.id, message.message_id)
                ok += 1
            except Exception:
                fail += 1
            time.sleep(0.05)
        send_rich_text(message.chat.id, f'{ce('mic2')} *تمت الإذاعة الصوتية\\!*\n{ce('medal')} *نجحت:* {ok}\n{ce('ban_on')} *فشلت:* {fail}', parse_mode='MarkdownV2')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'ban_user':
        if not message.text or not message.text.strip().isdigit():
            reply_rich_text(message, f'{ce('warn')} *ابعت آيدي رقمي صحيح\\.*', parse_mode='MarkdownV2')
            return
        target_id = int(message.text.strip())

        def _ban(dd):
            if target_id not in dd.get('banned_users', []):
                dd.setdefault('banned_users', []).append(target_id)
        update_admin_data(_ban)
        reply_rich_text(message, f'{ce('ban_on')} *تم حظر المستخدم* `{target_id}` *من استخدام البوت\\.*', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'unban_user':
        if not message.text or not message.text.strip().isdigit():
            reply_rich_text(message, f'{ce('warn')} *ابعت آيدي رقمي صحيح\\.*', parse_mode='MarkdownV2')
            return
        target_id = int(message.text.strip())

        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        def _unban(dd):
            if target_id in dd.get('banned_users', []):
                dd['banned_users'].remove(target_id)
        update_admin_data(_unban)
        reply_rich_text(message, f'{ce('ban_off')} *تم فك حظر المستخدم* `{target_id}`*\\.*', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'ban_group':
        text = (message.text or '').strip()
        if not re.fullmatch('-?\\d+', text):
            reply_rich_text(message, f'{ce('warn')} *ابعت آيدي جروب رقمي صحيح\\.*', parse_mode='MarkdownV2')
            return
        target_id = int(text)

        def _ban_g(dd):
            if target_id not in dd.get('banned_groups', []):
                dd.setdefault('banned_groups', []).append(target_id)
            dd.get('groups', {}).pop(str(target_id), None)
        update_admin_data(_ban_g)
        try:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            bot.leave_chat(target_id)
            left_note = f'{ce('check')} *وسابه فورًا\\.*'
        except Exception:
            left_note = f'{ce('bulb')} *مش موجود جواه دلوقتي، هيرفض يدخله تاني لو اتضاف\\.*'
        reply_rich_text(message, f'{ce('ban_on')} *تم حظر الجروب* `{target_id}` *\\.* {left_note}', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        return
    if action == 'unban_group':
        text = (message.text or '').strip()
        if not re.fullmatch('-?\\d+', text):
            reply_rich_text(message, f'{ce('warn')} *ابعت آيدي جروب رقمي صحيح\\.*', parse_mode='MarkdownV2')
            return
        target_id = int(text)

        def _unban_g(dd):
            if target_id in dd.get('banned_groups', []):
                dd['banned_groups'].remove(target_id)
        update_admin_data(_unban_g)
        reply_rich_text(message, f'{ce('ban_off')} *تم فك حظر الجروب* `{target_id}`*\\.*', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    if action == 'setup_token':
        if not message.text:
            reply_rich_text(message, f'{ce('warn')} *ابعت التوكن كنص\\.*', parse_mode='MarkdownV2')
            return
        token = message.text.strip()
        if not re.fullmatch('\\d{6,12}:[A-Za-z0-9_-]{30,}', token):
            reply_rich_text(message, f'\n{ce('warn')} *صيغة التوكن غلط\\!*\n\n{ce('bulb')} *التوكن بيجيلك من* @BotFather *بالشكل ده:*\n`123456789:ABCdefGhIJKlmNoPQRstuVwxYZ`\n', parse_mode='MarkdownV2')
            return
        if token in CHILD_BOTS:
            reply_rich_text(message, f'{ce('warn')} *البوت ده منصّب فعلاً\\!*', parse_mode='MarkdownV2')
            ADMIN_STATE.pop(uid, None)
            return
        try:
            test_bot = telebot.TeleBot(token)
            me = test_bot.get_me()
        except Exception as e:
            reply_rich_text(message, f'\n{ce('ban_on')} *التوكن غير صحيح أو مرفوض من تيليجرام\\!*\n\n{ce('warn')} *السبب:* `{esc(str(e))}`\n', parse_mode='MarkdownV2')
            ADMIN_STATE.pop(uid, None)
            return
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        ident = {'token': token, 'bot_username': me.username}
        ADMIN_STATE[uid] = {'action': 'setup_name', 'identity': ident}
        reply_rich_text(message, f'\n{ce('check')} *التوكن سليم — البوت:* *@{esc(me.username)}*\n\n{ce('num1')} *الخطوة 1 — اكتب اسم البوت اللي هيظهر للمستخدمين:*\n', parse_mode='MarkdownV2')
        return
    if action == 'setup_name':
        if not message.text:
            reply_rich_text(message, f'{ce('warn')} *ابعت اسم البوت كنص\\.*', parse_mode='MarkdownV2')
            return
        ident = state.get('identity', {})
        ident['name'] = message.text.strip()
        ADMIN_STATE[uid] = {'action': 'setup_card_photo', 'identity': ident}
        reply_rich_text(message, f'\n{ce('check')} *تم حفظ الاسم\\!*\n\n{ce('num2')} *الخطوة 2 — ابعت صورة كارت تشغيل الأغاني في الاتصال* {ce('music2')}\n*\\(الصورة دي هتظهر خلفية لكارت الآن يعزف داخل البوت\\)*\n{ce('bulb')} *أو اكتب* `تخطي` *للتخطي*\n', parse_mode='MarkdownV2')
        return
    if action == 'setup_card_photo':
        ident = state.get('identity', {})
        if message.content_type == 'photo':
            try:
                file_id = message.photo[-1].file_id
                ident['card_photo'] = bot.get_file_url(file_id)
            except Exception as e:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                log_err('setup_card_photo', e)
        elif message.text and message.text.strip() in ('تخطي', 'skip', '/skip'):
            pass
        else:
            reply_rich_text(message, f'{ce('warn')} *ابعت صورة أو اكتب* `تخطي`*\\.*', parse_mode='MarkdownV2')
            return
        ADMIN_STATE[uid] = {'action': 'setup_dev_photo', 'identity': ident}
        reply_rich_text(message, f'\n{ce('check')} *تم\\!*\n\n{ce('num3b')} *الخطوة 3 — ابعت صورة المطوّر* {ce('person_add')}\n{ce('bulb')} *أو اكتب* `تخطي` *للتخطي*\n', parse_mode='MarkdownV2')
        return
    if action == 'setup_dev_photo':
        ident = state.get('identity', {})
        if message.content_type == 'photo':
            try:
                file_id = message.photo[-1].file_id
                ident['dev_photo'] = bot.get_file_url(file_id)
            except Exception as e:
                log_err('setup_dev_photo', e)
        elif message.text and message.text.strip() in ('تخطي', 'skip', '/skip'):
            pass
        else:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            reply_rich_text(message, f'{ce('warn')} *ابعت صورة أو اكتب* `تخطي`*\\.*', parse_mode='MarkdownV2')
            return
        ADMIN_STATE[uid] = {'action': 'setup_developer', 'identity': ident}
        reply_rich_text(message, f'\n{ce('check')} *تم\\!*\n\n{ce('num4')} *الخطوة 4 — ابعت يوزر المطوّر بدون @* {ce('robot')}\n*مثال:* `Dev_XN`\n', parse_mode='MarkdownV2')
        return
    if action == 'setup_developer':
        if not message.text:
            reply_rich_text(message, f'{ce('warn')} *ابعت يوزر المطور كنص\\.*', parse_mode='MarkdownV2')
            return
        ident = state.get('identity', {})
        ident['developer'] = message.text.strip().lstrip('@')
        ADMIN_STATE[uid] = {'action': 'setup_channel', 'identity': ident}
        reply_rich_text(message, f'\n{ce('check')} *تم\\!*\n\n{ce('num5')} *الخطوة 5 — ابعت رابط قناة البوت الجديد* {ce('globe2')}\n{ce('bulb')} *أو اكتب* `تخطي`\n', parse_mode='MarkdownV2')
        return
    if action == 'setup_channel':
        ident = state.get('identity', {})
        if message.text and message.text.strip() not in ('تخطي', 'skip', '/skip'):
            ident['channel'] = message.text.strip()
        ADMIN_STATE[uid] = {'action': 'setup_buylink', 'identity': ident}
        reply_rich_text(message, f'\n{ce('check')} *تم\\!*\n\n{ce('num6')} *الخطوة 6 — ابعت رابط شراء بوت زيه* {ce('diamond')}\n{ce('bulb')} *أو اكتب* `تخطي`\n', parse_mode='MarkdownV2')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    if action == 'setup_buylink':
        ident = state.get('identity', {})
        if message.text and message.text.strip() not in ('تخطي', 'skip', '/skip'):
            ident['buy_link'] = message.text.strip()
        ADMIN_STATE[uid] = {'action': 'setup_api_id', 'identity': ident}
        reply_rich_text(message, f'\n{ce('check')} *تم\\!*\n\n{ce('num7')} *الخطوة 7 — بيانات الحساب المساعد \\(لتشغيل الأغاني في الاتصال\\)*\n{ce('lock2')} *ابعت* *API\\_ID* *من* my\\.telegram\\.org\n{ce('bulb')} *أو اكتب* `تخطي` *لو هتضبطها بعدين من حساب المساعد*\n', parse_mode='MarkdownV2')
        return
    if action == 'setup_api_id':
        ident = state.get('identity', {})
        if message.text and message.text.strip() not in ('تخطي', 'skip', '/skip'):
            if not message.text.strip().isdigit():
                reply_rich_text(message, f'{ce('warn')} *API\\_ID لازم يكون أرقام فقط، أو اكتب* `تخطي`*\\.*', parse_mode='MarkdownV2')
                return
            ident['api_id'] = message.text.strip()
        ADMIN_STATE[uid] = {'action': 'setup_api_hash', 'identity': ident}
        reply_rich_text(message, f'\n{ce('check')} *تم\\!*\n\n{ce('num8')} *الخطوة 8 — ابعت* *API\\_HASH* *من* my\\.telegram\\.org\n{ce('bulb')} *أو اكتب* `تخطي`\n', parse_mode='MarkdownV2')
        return
    if action == 'setup_api_hash':
        ident = state.get('identity', {})
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if message.text and message.text.strip() not in ('تخطي', 'skip', '/skip'):
            ident['api_hash'] = message.text.strip()
        ADMIN_STATE[uid] = {'action': 'setup_assistant_phone', 'identity': ident}
        reply_rich_text(message, f'\n{ce('check')} *تم\\!*\n\n{ce('num9')} *الخطوة 9 — ابعت رقم الحساب المساعد بالصيغة الدولية* {ce('mail')}\n*مثال:* `\\+201234567890`\n{ce('bulb')} *أو اكتب* `تخطي`\n', parse_mode='MarkdownV2')
        return
    if action == 'setup_assistant_phone':
        ident = state.get('identity', {})
        if message.text and message.text.strip() not in ('تخطي', 'skip', '/skip'):
            raw = message.text.strip()
            cleaned = re.sub('[\\s\\-\\(\\)]', '', raw)
            if cleaned.startswith('00'):
                cleaned = '+' + cleaned[2:]
            elif not cleaned.startswith('+'):
                cleaned = '+' + cleaned
            if not re.fullmatch('\\+\\d{8,15}', cleaned):
                reply_rich_text(message, f'\n{ce('warn')} *صيغة الرقم غلط\\!*\n\n{ce('bulb')} *اكتب الرقم بالصيغة الدولية \\(أو 00\\) أو اكتب* `تخطي`\n*مثال:* `\\+201234567890`\n', parse_mode='MarkdownV2')
                return
            ident['assistant_phone'] = cleaned
        ADMIN_STATE[uid] = {'action': 'setup_confirm', 'identity': ident}
        summary = f'\n{ce('rocket')} *《 ملخّص تنصيب البوت الجديد 》*\n\n{ce('robot')} *البوت:* *@{esc(ident.get('bot_username', '—'))}*\n{ce('sparkles')} *الاسم:* *{esc(ident.get('name', '—'))}*\n{ce('music2')} *كارت الأغاني:* *{('مرفوعة ✅' if ident.get('card_photo') else 'بدون')}*\n{ce('person_add')} *صورة المطور:* *{('مرفوعة ✅' if ident.get('dev_photo') else 'بدون')}*\n{ce('robot')} *يوزر المطور:* *@{esc(ident.get('developer', '—'))}*\n{ce('globe2')} *القناة:* *{esc(ident.get('channel', 'بدون'))}*\n{ce('diamond')} *رابط الشراء:* *{esc(ident.get('buy_link', 'بدون'))}*\n{ce('lock2')} *API\\_ID:* *{esc(ident.get('api_id', 'بدون'))}*\n{ce('lock')} *API\\_HASH:* *{('محفوظ ✅' if ident.get('api_hash') else 'بدون')}*\n{ce('mail')} *رقم المساعد:* *{esc(ident.get('assistant_phone', 'بدون'))}*\n\n{ce('question')} *هل تريد تشغيل وتنصيب البوت ده فعلاً الآن؟*\n'
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        mk2 = types.InlineKeyboardMarkup()
        mk2.row(types.InlineKeyboardButton(text='نعم، نصّب البوت', callback_data='setup_confirm_yes', style='success', icon_custom_emoji_id=CE['check']), types.InlineKeyboardButton(text='لا، إلغاء', callback_data='setup_confirm_no', style='danger', icon_custom_emoji_id=CE['redx']))
        photo = ident.get('card_photo') or ident.get('dev_photo')
        sent_ok = False
        if photo:
            try:
                send_rich_media_photo(message.chat.id, photo, caption=summary, reply_markup=mk2, parse_mode='MarkdownV2')
                sent_ok = True
            except Exception as e:
                log_err('setup_confirm_send_photo', e)
        if not sent_ok:
            try:
                send_rich_text(message.chat.id, summary, reply_markup=mk2, parse_mode='MarkdownV2')
                sent_ok = True
            except Exception as e:
                log_err('setup_confirm_send_message', e)
        if not sent_ok:
            try:
                plain = re.sub('!\\[[^\\]]*\\]\\(tg://emoji\\?id=\\d+\\)', '', summary)
                plain = plain.replace('\\', '').replace('*', '')
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                send_rich_text(message.chat.id, plain, reply_markup=mk2)
            except Exception as e:
                log_err('setup_confirm_send_fallback', e)
                reply_rich_text(message, "تم تجميع بيانات البوت، لكن حصل خطأ في عرض الملخص. اضغط 'نعم، نصّب البوت' تحت أو ابعت /admin من جديد.", reply_markup=mk2)
        return
    if action == 'setup_confirm':
        reply_rich_text(message, f'{ce('bulb')} *استخدم الأزرار فوق للتأكيد أو الإلغاء، أو ابعت* /admin *تاني لو الأزرار اتمسحت\\.*', parse_mode='MarkdownV2')
        return
    if action == 'assistant_session_string':
        if not message.text:
            return
        session_str = message.text.strip()
        if len(session_str) < 80:
            reply_rich_text(message, f'{ce('warn')} *كود الجلسة قصير أو غير صالح. ابعت String Session كاملة كنص.*', parse_mode='MarkdownV2')
            return
        try:
            session_str, phone = assistant_validate_session(session_str)
            d = load_admin_data()
            d['assistant_session'] = session_str
            d['assistant_phone'] = phone
            save_admin_data(d)
            save_session_file(session_str, phone)
            reset_assistant_runtime()
            reply_rich_text(message, f'{ce('check')} *تم تفعيل الجلسة بنجاح! الحساب المساعد جاهز لتشغيل الأغاني بالاتصال.*', parse_mode='MarkdownV2')
            ADMIN_STATE.pop(uid, None)
        except Exception as e:
            log_err('assistant_session_string', e)
            reply_rich_text(message, f'{ce('ban_on')} *الجلسة غير صالحة أو منتهية:* `{esc(str(e))}`', parse_mode='MarkdownV2')
        return
    if action in ('assistant_qr_pending', 'assistant2_qr_pending'):
        reply_rich_text(message, f'{ce('loading')} *انتظر مسح الباركود وإكمال تسجيل الدخول.*', parse_mode='MarkdownV2')
        return
    if action == 'assistant_phone':
        if not message.text:
            return
        raw = message.text.strip()
        if raw in ('تخطي', 'skip', '/skip', 'الغاء', 'إلغاء'):
            ADMIN_STATE.pop(uid, None)
            reply_rich_text(message, f'{ce('check')} *تم الإلغاء، لم يتم تغيير حساب المساعد\\.*', parse_mode='MarkdownV2')
            return
        cleaned = re.sub('[\\s\\-\\(\\)]', '', raw)
        if cleaned.startswith('00'):
            cleaned = '+' + cleaned[2:]
        elif not cleaned.startswith('+'):
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            cleaned = '+' + cleaned
        if not re.fullmatch('\\+\\d{8,15}', cleaned):
            reply_rich_text(message, f'\n{ce('warn')} *صيغة الرقم غلط\\!*\n\n{ce('bulb')} *اكتب الرقم بالصيغة الدولية وبيبدأ بـ* `\\+` *\\(أو 00\\)*\n*وبدون مسافات أو رموز زيادة*\n*مثال:* `\\+201234567890`\n{ce('bulb')} *أو اكتب* `تخطي` *للإلغاء*\n', parse_mode='MarkdownV2')
            return
        phone = cleaned
        ADMIN_STATE[uid] = {'action': 'assistant_phone_pending', 'phone': phone}
        wait_msg = reply_rich_text(message, f'\n{ce('loading')} *جاري إرسال كود التحقق\\.\\.\\.*\n{ce('bulb')} *ده بياخد لحظات، استنى من فضلك*\n', parse_mode='MarkdownV2')

        def _send_code_bg():
            try:
                client, code_hash = assistant_send_code(phone, timeout=25)
            except Exception as e:
                log_err('assistant_send_code_bg', e)
                ADMIN_STATE.pop(uid, None)
                try:
                    edit_rich_text(f'\n{ce('ban_on')} *فشل إرسال كود التحقق\\!*\n\n{ce('warn')} *السبب:* `{esc(str(e))}`\n{ce('bulb')} *تأكد إن السيرفر قادر يوصل لتيليجرام \\(لا يوجد حظر/فايروول\\) وجرب تاني\\.*\n', message.chat.id, wait_msg.message_id, parse_mode='MarkdownV2')
                except Exception:
                    pass
                return
            if ADMIN_STATE.get(uid, {}).get('action') != 'assistant_phone_pending':
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                return
            ADMIN_STATE[uid] = {'action': 'assistant_code', 'phone': phone, 'client': client, 'code_hash': code_hash}
            try:
                edit_rich_text(f'\n{ce('mail')} *تم إرسال كود التحقق\\!* {ce('bolt')}\n\n{ce('sparkles')} *افتح تيليجرام وشوف الكود اللي وصلك*\n{ce('bulb')} *ابعت الكود هنا كما هو \\(بالنقط لو فيها\\)*\n', message.chat.id, wait_msg.message_id, parse_mode='MarkdownV2')
            except Exception as e:
                log_err('assistant_send_code_notify', e)
        threading.Thread(target=_send_code_bg, daemon=True).start()
        return
    if action == 'assistant_code':
        if not message.text:
            return
        code = message.text.strip()
        st = ADMIN_STATE[uid]
        try:
            session_str = assistant_sign_in(st['client'], st['phone'], st['code_hash'], code)
            d = load_admin_data()
            d['assistant_session'] = session_str
            d['assistant_phone'] = st['phone']
            save_admin_data(d)
            save_session_file(session_str, st['phone'])
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            reply_rich_text(message, f'\n{ce('check')} *تم تسجيل الدخول بنجاح\\!* {ce('robot')}\n\n{ce('bolt')} *الحساب المساعد جاهز لتشغيل الأغاني في الاتصال*\n{ce('music')} *اكتب:* `شغل اسم الأغنية` *في أي جروب*\n{ce('history')} *تم حفظ* `session_data.json` *— هيوصلك دلوقتي كملف تقدر تبعته تاني لاستخدام نفس الجلسة فورًا*\n', parse_mode='MarkdownV2')
            ADMIN_STATE.pop(uid, None)
        except NeedsTwoFA:
            ADMIN_STATE[uid] = {**st, 'action': 'assistant_2fa'}
            reply_rich_text(message, f'\n{ce('lock2')} *التحقق بخطوتين مفعّل\\!*\n\n{ce('shield')} *الحساب محمي بكلمة سر إضافية*\n{ce('sparkles')} *ابعت كلمة السر \\(2FA\\) هنا:*\n', parse_mode='MarkdownV2')
        except Exception as e:
            reply_rich_text(message, f'\n{ce('ban_on')} *الكود غلط أو انتهت صلاحيته\\!*\n\n{ce('warn')} *السبب:* `{esc(str(e))}`\n{ce('bulb')} *ارجع وجرب تاني من /admin*\n', parse_mode='MarkdownV2')
            ADMIN_STATE.pop(uid, None)
        return
    if action in ('assistant_2fa', 'assistant2_2fa'):
        if not message.text:
            return
        password = message.text.strip()
        st = ADMIN_STATE[uid]
        try:
            session_str = assistant_sign_in_2fa(st['client'], password)
            d = load_admin_data()
            is_channel_slot = action == 'assistant2_2fa'
            if is_channel_slot:
                d['assistant2_session'] = session_str
                d['assistant2_phone'] = st.get('phone', '')
            else:
                d['assistant_session'] = session_str
                d['assistant_phone'] = st['phone']
            save_admin_data(d)
            if not is_channel_slot:
                save_session_file(session_str, st['phone'])
            reset_assistant_runtime('channel' if is_channel_slot else 'group')
            if is_channel_slot:
                reply_rich_text(message, f'\\n{ce('check')} *تم تسجيل المساعد الثاني للقنوات بنجاح وحفظ جلسته بشكل مستقل.*\\n', parse_mode='MarkdownV2')
            else:
                reply_rich_text(message, f'\\n{ce('check')} *تم تسجيل المساعد الأول للكروبات بنجاح.*\\n', parse_mode='MarkdownV2')
                send_session_file_to_chat(message.chat.id)
        except Exception as e:
            reply_rich_text(message, f'\n{ce('ban_on')} *كلمة السر غلطة\\!*\n\n{ce('warn')} *السبب:* `{esc(str(e))}`\n', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
        return

def _ensure_pkg(package, module):
    """Install a missing optional dependency once."""
    proc = subprocess.run([sys.executable, '-m', 'pip', 'install', package], capture_output=True, text=True, timeout=300)
    if proc.returncode != 0:
        raise ImportError(f'{module} is missing; install it with: pip install {package}')
    import importlib
    importlib.invalidate_caches()

def esc(text: str) -> str:
    if not isinstance(text, str):
        text = str(text)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    for ch in '\\_*[]()~`>#+-=|{}.!':
        text = text.replace(ch, '\\' + ch)
    return text
E = {'eyes': '5210956306952758910', 'bolt': '5456140674028019486', 'check': '5206607081334906820', 'music': '5463107823946717464', 'gear': '5341715473882955310', 'sparkles': '5325547803936572038', 'lock': '5296369303661067030', 'diamond': '5427168083074628963', 'redx': '5210952531676504517', 'fire': '5424972470023104089', 'party': '5461151367559141950', 'medal': '5217822164362739968', 'smile': '5461117441612462242', 'globe': '5447410659077661506', 'loading': '5375338737028841420', 'mail': '5253742260054409879', 'question': '5436113877181941026', 'robot': '5269531045165816230', 'shield': '5296369303661067030', 'mute_on': '5260293700088511294', 'mute_off': '5388632425314140043', 'ban_on': '5240241223632954241', 'no_entry': '5240241223632954241', 'ban_off': '5206607081334906820', 'kick': '5276032951342088188', 'warn': '5274099962655816924', 'warn2': '5274099962655816924', 'triangle': '5447644880824181073', 'triangle2': '5334544901428229844', 'percent': '5229064374403998351', 'graph': '5231200819986047254', 'chart_up': '5244837092042750681', 'chart_dn': '5406745015365943482', 'hand': '5334544901428229844', 'handshake': '5461117441612462242', 'finger': '5271604874419647061', 'verified': '5206607081334906820', 'muscle': '5334544901428229844', 'clap': '5334544901428229844', 'thumbs': '5334544901428229844', 'fist': '5334544901428229844', 'wave': '5461117441612462242', 'cross': '5210952531676504517', 'pct': '5229064374403998351', 'hook': '5397916757333654639', 'mic': '5224736245665511429', 'trash': '5445267414562389170', 'chat': '5443038326535759644', 'cogwheel': '5341715473882955310', 'target': '5391032818111363540', 'flag_in': '5397782960512444700', 'feather': '5395444784611480792', 'grid_s': '5334544901428229844', 'gamepad': '5361741454685256344', 'heart_p': '5337080053119336309', 'spark': '5276032951342088188', 'flame': '5334544901428229844', 'flag_wh': '5334544901428229844', 'ribbon': '5222444124698853913', 'mic2': '5224736245665511429', 'play_btn': '5348125953090403204', 'info_box': '5334544901428229844', 'arrow_r': '5397916757333654639', 'arrow_d': '5406745015365943482', 'tape': '5305265301917549162', 'clover': '5334544901428229844', 'cursor': '5334544901428229844', 'num3': '5438496463044752972', 'num1': '5438496463044752972', 'num2': '5438496463044752972', 'num3b': '5438496463044752972', 'num4': '5438496463044752972', 'num5': '5438496463044752972', 'num6': '5438496463044752972', 'num7': '5438496463044752972', 'num8': '5438496463044752972', 'num9': '5438496463044752972', 'num10': '5438496463044752972', 'bell': '5458603043203327669', 'flag_r': '5334544901428229844', 'target2': '5334544901428229844', 'lightning': '5456140674028019486', 'trophy': '5217822164362739968', 'rocket': '5424972470023104089', 'pct100': '5341498088408234504', 'globe2': '5447410659077661506', 'music2': '5463107823946717464', 'lock2': '5296369303661067030', 'btn_commands': '5334544901428229844', 'btn_channel': '5271604874419647061', 'btn_addgroup': '5397916757333654639', 'btn_dev': '5461117441612462242', 'btn_buybot': '5427168083074628963', 'moon': '5449569374065152798', 'captcha': '5251203410396458957', 'link2': '5271604874419647061', 'refresh': '5334544901428229844', 'approve': '5206607081334906820', 'person_add': '5397916757333654639', 'stopwatch': '5386367538735104399', 'history': '5413879192267805083', 'guard': '5251203410396458957', 'pin_loc': '5334544901428229844', 'bulb': '5422439311196834318', 'compass': '5334544901428229844', 'star_o': '5438496463044752972', 'pack_down_1': '5406745015365943482', 'pack_eye_1': '5210956306952758910', 'pack_eye_2': '5210956306952758910', 'pack_eye_3': '5210956306952758910', 'pack_up_1': '5449683594425410231', 'pack_down_2': '5406745015365943482', 'pack_up_2': '5449683594425410231', 'pack_share_1': '5271604874419647061', 'pack_up_3': '5449683594425410231', 'pack_shield_1': '5251203410396458957', 'pack_shield_2': '5251203410396458957', 'pack_shield_3': '5251203410396458957', 'pack_share_2': '5271604874419647061', 'pack_in_1': '5334544901428229844', 'pack_in_2': '5334544901428229844', 'pack_in_3': '5334544901428229844', 'pack_folder_1': '5282843764451195532', 'pack_folder_2': '5282843764451195532', 'pack_folder_3': '5282843764451195532', 'pack_folder_4': '5282843764451195532', 'pack_loud_1': '5388632425314140043', 'pack_loud_2': '5388632425314140043', 'pack_loud_3': '5388632425314140043', 'pack_bell_1': '5458603043203327669', 'pack_bell_2': '5458603043203327669', 'pack_sound': '5388632425314140043', 'pack_mute': '5388632425314140043', 'pack_quiet': '5388632425314140043', 'pack_camera_1': '5334544901428229844', 'pack_camera_2': '5334544901428229844', 'pack_camera_3': '5334544901428229844', 'pack_camera_4': '5334544901428229844', 'pack_notify_1': '5458603043203327669', 'pack_notify_2': '5458603043203327669', 'pack_notify_off': '5458603043203327669', 'pack_notify_3': '5458603043203327669', 'pack_book_1': '5282843764451195532', 'pack_book_2': '5282843764451195532', 'pack_left': '5416117059207572332', 'pack_image': '5282843764451195532', 'pack_num5': '5334544901428229844', 'pack_num2': '5334544901428229844', 'pack_alarm': '5458603043203327669', 'pack_chat_1': '5443038326535759644', 'pack_chat_2': '5443038326535759644', 'pack_robot': '5334544901428229844', 'pack_phone_1': '5461117441612462242', 'pack_phone_2': '5461117441612462242', 'pack_group_1': '5449683594425410231', 'pack_user_1': '5461117441612462242', 'pack_group_2': '5449683594425410231', 'pack_gift': '5461151367559141950', 'pack_masks': '5334544901428229844', 'pack_user_2': '5461117441612462242', 'pack_wave': '5456140674028019486', 'pack_party': '5461151367559141950', 'pack_clap': '5334544901428229844', 'pack_wave_2': '5456140674028019486', 'pack_food': '5334544901428229844', 'pack_cake': '5461151367559141950', 'pack_map': '5447410659077661506', 'pack_home': '5416041192905265756', 'pack_bolt': '5456140674028019486', 'pack_wifi': '5447410659077661506', 'pack_hidden': '5210956306952758910', 'pack_brush_1': '5395444784611480792', 'pack_brush_2': '5395444784611480792', 'arrow_next': '5416117059207572332', 'airplane': '5447410659077661506', 'music_note': '5463107823946717464', 'person_ok': '5461117441612462242', 'map_pin': '5391032818111363540', 'diamond_ok': '5427168083074628963', 'verify_person': '5206607081334906820'}
CE = E
F = {'eyes': '👀', 'bolt': '⚡️', 'check': '✔️', 'music': '🎵', 'gear': '⚙️', 'sparkles': '✨', 'lock': '🔒', 'diamond': '💎', 'redx': '❌', 'fire': '🔥', 'party': '🎉', 'medal': '👑', 'smile': '🙂', 'globe': '🌐', 'loading': '🔄', 'mail': '✉️', 'question': '❓', 'robot': '🤡', 'shield': '🔒', 'mute_on': '⛔️', 'mute_off': '🔈', 'ban_on': '🚫', 'no_entry': '🚫', 'ban_off': '✔️', 'kick': '💥', 'warn': '❗️', 'warn2': '❗️', 'triangle': '⚠️', 'triangle2': 'ℹ️', 'percent': '🛍', 'graph': '📊', 'chart_up': '📈', 'chart_dn': '⬇️', 'hand': 'ℹ️', 'handshake': '🙂', 'finger': '🔗', 'verified': '✔️', 'muscle': 'ℹ️', 'clap': 'ℹ️', 'thumbs': 'ℹ️', 'fist': 'ℹ️', 'wave': '🙂', 'cross': '❌', 'pct': '🛍', 'hook': '➕', 'mic': '🎤', 'trash': '🗑', 'chat': '💬', 'cogwheel': '⚙️', 'target': '📍', 'flag_in': '📌', 'feather': '✏️', 'grid_s': 'ℹ️', 'gamepad': '🎮', 'heart_p': '👍', 'spark': '💥', 'flame': 'ℹ️', 'flag_wh': 'ℹ️', 'ribbon': '🔖', 'mic2': '🎤', 'play_btn': '▶️', 'info_box': 'ℹ️', 'arrow_r': '➕', 'arrow_d': '⬇️', 'tape': '📎', 'clover': 'ℹ️', 'cursor': 'ℹ️', 'num3': '⭐️', 'num1': '⭐️', 'num2': '⭐️', 'num3b': '⭐️', 'num4': '⭐️', 'num5': '⭐️', 'num6': '⭐️', 'num7': '⭐️', 'num8': '⭐️', 'num9': '⭐️', 'num10': '⭐️', 'bell': '🔔', 'flag_r': 'ℹ️', 'target2': 'ℹ️', 'lightning': '⚡️', 'trophy': '👑', 'rocket': '🔥', 'pct100': '💯', 'globe2': '🌐', 'music2': '🎵', 'lock2': '🔒', 'btn_commands': 'ℹ️', 'btn_channel': '🔗', 'btn_addgroup': '➕', 'btn_dev': '🙂', 'btn_buybot': '💎', 'moon': '🌛', 'captcha': '🛡', 'link2': '🔗', 'refresh': 'ℹ️', 'approve': '✔️', 'person_add': '➕', 'stopwatch': '⌛', 'history': '🗓', 'guard': '🛡', 'pin_loc': 'ℹ️', 'bulb': '💡', 'compass': 'ℹ️', 'star_o': '⭐️', 'pack_down_1': '⬇️', 'pack_eye_1': '👀', 'pack_eye_2': '👀', 'pack_eye_3': '👀', 'pack_up_1': '🔼', 'pack_down_2': '⬇️', 'pack_up_2': '🔼', 'pack_share_1': '🔗', 'pack_up_3': '🔼', 'pack_shield_1': '🛡', 'pack_shield_2': '🛡', 'pack_shield_3': '🛡', 'pack_share_2': '🔗', 'pack_in_1': 'ℹ️', 'pack_in_2': 'ℹ️', 'pack_in_3': 'ℹ️', 'pack_folder_1': '🖥', 'pack_folder_2': '🖥', 'pack_folder_3': '🖥', 'pack_folder_4': '🖥', 'pack_loud_1': '🔈', 'pack_loud_2': '🔈', 'pack_loud_3': '🔈', 'pack_bell_1': '🔔', 'pack_bell_2': '🔔', 'pack_sound': '🔈', 'pack_mute': '🔈', 'pack_quiet': '🔈', 'pack_camera_1': 'ℹ️', 'pack_camera_2': 'ℹ️', 'pack_camera_3': 'ℹ️', 'pack_camera_4': 'ℹ️', 'pack_notify_1': '🔔', 'pack_notify_2': '🔔', 'pack_notify_off': '🔔', 'pack_notify_3': '🔔', 'pack_book_1': '🖥', 'pack_book_2': '🖥', 'pack_left': '➡️', 'pack_image': '🖥', 'pack_num5': 'ℹ️', 'pack_num2': 'ℹ️', 'pack_alarm': '🔔', 'pack_chat_1': '💬', 'pack_chat_2': '💬', 'pack_robot': 'ℹ️', 'pack_phone_1': '🙂', 'pack_phone_2': '🙂', 'pack_group_1': '🔼', 'pack_user_1': '🙂', 'pack_group_2': '🔼', 'pack_gift': '🎉', 'pack_masks': 'ℹ️', 'pack_user_2': '🙂', 'pack_wave': '⚡️', 'pack_party': '🎉', 'pack_clap': 'ℹ️', 'pack_wave_2': '⚡️', 'pack_food': 'ℹ️', 'pack_cake': '🎉', 'pack_map': '🌐', 'pack_home': '🏠', 'pack_bolt': '⚡️', 'pack_wifi': '🌐', 'pack_hidden': '👀', 'pack_brush_1': '✏️', 'pack_brush_2': '✏️', 'arrow_next': '➡️', 'airplane': '🌐', 'music_note': '🎵', 'person_ok': '🙂', 'map_pin': '📍', 'diamond_ok': '💎', 'verify_person': '✔️'}

def ce(*args):
    key = str(args[-1])
    return f'<tg-emoji emoji-id="{E[key]}">{F[key]}</tg-emoji>'

def hce(*args):
    return ce(*args)

def rce(*args):
    return ce(*args)

def dbtn(text, key, callback_data=None, url=None, style='danger'):
    """يبني زرًا ملوّنًا إن كانت نسخة المكتبة تدعم ذلك، وإلا زرًا عاديًا.

    بعض إصدارات pyTelegramBotAPI القديمة ترفض الحقول style و
    icon_custom_emoji_id أثناء إنشاء InlineKeyboardButton، وكان ذلك يمنع
    إنشاء القائمة كلها قبل الوصول لأي fallback. لذلك الفشل هنا يتحول لزر
    Telegram قياسي بدل إخفاء الكيبورد بالكامل.
    """
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    kwargs = {'text': text, 'style': style, 'icon_custom_emoji_id': CE[key]}
    if callback_data:
        kwargs['callback_data'] = callback_data
    if url:
        kwargs['url'] = url
    try:
        return types.InlineKeyboardButton(**kwargs)
    except (TypeError, ValueError):
        plain = {'text': text}
        if callback_data:
            plain['callback_data'] = callback_data
        if url:
            plain['url'] = url
        return types.InlineKeyboardButton(**plain)

def pbtn(text, key, callback_data=None, url=None):
    """زرار أزرق (primary) بإيموجي مميزة."""
    return dbtn(text, key, callback_data=callback_data, url=url, style='primary')

def gbtn(text, key, callback_data=None, url=None):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """زرار أخضر (success) بإيموجي مميزة."""
    return dbtn(text, key, callback_data=callback_data, url=url, style='success')

def rich_button_html(text, callback_data=None, url=None, copy_text=None, style=None, emoji_html=''):
    """Build a RichMessageButton with a catalog custom emoji and an allowed style."""
    label_text = _plain_button_label(text)
    icon_key = _button_icon_key(label_text, callback_data=callback_data, url=url)
    style = style if style in {'primary', 'success', 'danger'} else _button_style(label_text, callback_data)
    icon_markup = emoji_html or rce(icon_key)
    label = f'{icon_markup}{esc_html(label_text)}'
    if url:
        return f'<tg-button type="url" style="{style}" url="{esc_html(url)}">{label}</tg-button>'
    if copy_text is not None:
        return f'<tg-button type="copy_text" style="{style}" text="{esc_html(copy_text)}">{label}</tg-button>'
    return f'<tg-button type="callback_data" style="{style}" data="{esc_html(callback_data or '')}">{label}</tg-button>'

def esc_html(text: str) -> str:
    if not isinstance(text, str):
        text = str(text)
    return text.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;').replace('"', '&quot;')

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def send_rich_message(chat_id, html, reply_to_message_id=None):
    """بيبعت رسالة بستايل تجربه.py (sendRichMessage). بيرجع الـ message_id لو نجح، وإلا None."""
    try:
        html = _normalize_rich_html(html)
        payload = {'chat_id': chat_id, 'rich_message': {'html': html}}
        if reply_to_message_id:
            payload['reply_parameters'] = {'message_id': reply_to_message_id}
        r = requests.post(f'https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendRichMessage', json=payload, timeout=15)
        data = r.json()
        if data.get('ok'):
            return data['result']['message_id']
        logger.warning('sendRichMessage فشلت: %s', data.get('description'))
        return None
    except Exception as e:
        log_err('send_rich_message', e)
        return None

def send_rich_message_with_photo(chat_id, html, photo_bytes, media_id='cover', reply_to_message_id=None):
    """بيبعت Rich Message واحدة فيها الصورة + النص + الأزرار كلهم مع بعض
    (زي ما موضّح في core.telegram.org/bots/api#inputrichmessagemedia)، بدل ما
    تتبعت الصورة في رسالة والأزرار في رسالة تانية. لازم الـ html يحتوي على
    <img src="tg://photo?id={media_id}"/> في المكان اللي المفروض الصورة تظهر
    فيه. بيرجع الـ message_id لو نجح، وإلا None."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        html = _normalize_rich_html(html)
        rich_message = {'html': html, 'media': [{'id': media_id, 'media': {'type': 'photo', 'media': f'attach://{media_id}'}}]}
        data = {'chat_id': str(chat_id), 'rich_message': json.dumps(rich_message)}
        if reply_to_message_id:
            data['reply_parameters'] = json.dumps({'message_id': reply_to_message_id})
        files = {media_id: ('cover.jpg', photo_bytes, 'image/jpeg')}
        r = requests.post(f'https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendRichMessage', data=data, files=files, timeout=25)
        resp = r.json()
        if resp.get('ok'):
            return resp['result']['message_id']
        logger.warning('sendRichMessage (بصورة) فشلت: %s', resp.get('description'))
        return None
    except Exception as e:
        log_err('send_rich_message_with_photo', e)
        return None

def edit_rich_message(chat_id, message_id, html):
    """بيعدّل رسالة موجودة بستايل Rich Message. بيرجع True/False."""
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        html = _normalize_rich_html(html)
        r = requests.post(f'https://api.telegram.org/bot{TELEGRAM_TOKEN}/editMessageText', json={'chat_id': chat_id, 'message_id': message_id, 'rich_message': {'html': html}}, timeout=15)
        data = r.json()
        if data.get('ok'):
            return True
        logger.warning('editMessageText(rich_message) فشلت: %s', data.get('description'))
        return False
    except Exception as e:
        log_err('edit_rich_message', e)
        return False
_CHAT_TYPE_CACHE = {}

def _get_chat_type(chat_id):
    """بيرجع نوع الشات (private/group/supergroup/channel) مع كاش بسيط."""
    if chat_id in _CHAT_TYPE_CACHE:
        return _CHAT_TYPE_CACHE[chat_id]
    ctype = None
    try:
        ctype = bot.get_chat(chat_id).type
    except Exception:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        pass
    if ctype:
        _CHAT_TYPE_CACHE[chat_id] = ctype
    return ctype

def _is_channel_chat(chat_id):
    try:
        return _get_chat_type(chat_id) == 'channel'
    except Exception:
        return False
_CUSTOM_EMOJI_MD_RE = re.compile('!\\[([^\\]]*)\\]\\(tg://emoji\\?id=\\d+\\)')
_CUSTOM_EMOJI_HTML_RE = re.compile('<tg-emoji[^>]*>(.*?)</tg-emoji>', re.S)

def _strip_custom_emoji(text):
    """يشيل الإيموجي المميزة (custom emoji entities) من النص ويسيب الإيموجي
    العادي نفسه بدالها، عشان الرسالة تتبعت وتظهر صح في القنوات."""
    if not text:
        return text
    text = _CUSTOM_EMOJI_MD_RE.sub(lambda m: m.group(1), text)
    text = _CUSTOM_EMOJI_HTML_RE.sub(lambda m: m.group(1), text)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return text

def _strip_markup_custom_emoji(markup):
    """يشيل icon_custom_emoji_id من كل أزرار اللوحة (InlineKeyboardMarkup)."""
    try:
        rows = getattr(markup, 'keyboard', None)
        if not rows:
            return markup
        for row in rows:
            for btn in row:
                if getattr(btn, 'icon_custom_emoji_id', None):
                    btn.icon_custom_emoji_id = None
    except Exception:
        pass
    return markup

def _channel_sanitize(chat_id, text=None, reply_markup=None):
    """لو الشات ده قناة: يشيل الإيموجي المميزة من النص والأزرار. غير كده
    يسيب كل حاجة زي ما هي (الجروبات تفضل بإيموجيها المميزة عادي)."""
    if chat_id is not None and _is_channel_chat(chat_id):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if text is not None:
            text = _strip_custom_emoji(text)
        if reply_markup is not None:
            reply_markup = _strip_markup_custom_emoji(reply_markup)
    return (text, reply_markup)
_RICH_MEDIA_CACHE = {}
_ALLOWED_RICH_OPTIONS = {'business_connection_id', 'message_thread_id', 'direct_messages_topic_id', 'disable_notification', 'protect_content', 'allow_paid_broadcast', 'message_effect_id', 'suggested_post_parameters', 'ephemeral_message_parameters', 'link_preview_options', 'reply_parameters', 'reply_markup', 'inline_message_id'}
_EMOJI_SCAN_RE = re.compile('[\\U0001F000-\\U0001FAFF\\u2600-\\u27BF\\u2B00-\\u2BFF\\u2300-\\u23FF\\u2190-\\u21FF\\u2900-\\u297F\\u00A9\\u00AE\\u203C\\u2049\\u2122\\u2139\\u3030\\u303D\\u3297\\u3299\\uFE0F\\u200D]')
_FALLBACK_TO_ENTRY = {}
for _ek, _fallback in F.items():
    _FALLBACK_TO_ENTRY.setdefault(_fallback.replace('️', ''), (_ek, E[_ek], _fallback))
_EMOJI_MATCHES = sorted({f for f in F.values()}, key=len, reverse=True)
_EMOJI_MATCH_RE = re.compile('|'.join((re.escape(x) for x in _EMOJI_MATCHES)))
_CUSTOM_EMOJI_TAG_RE = re.compile('<tg-emoji\\b[^>]*>.*?</tg-emoji>', re.S)

def _emoji_to_custom_text(text):
    """Replace catalog emoji by tg-emoji tags and remove unsupported emoji glyphs."""
    text = str(text or '')
    chunks = []
    cursor = 0
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    for match in _CUSTOM_EMOJI_TAG_RE.finditer(text):
        chunks.append(_replace_emoji_segment(text[cursor:match.start()]))
        chunks.append(match.group(0))
        cursor = match.end()
    chunks.append(_replace_emoji_segment(text[cursor:]))
    return ''.join(chunks)

def _replace_emoji_segment(text):

    def replace_known(match):
        fallback = match.group(0)
        entry = _FALLBACK_TO_ENTRY.get(fallback.replace('️', ''))
        if not entry:
            return ''
        _key, emoji_id, display = entry
        return f'<tg-emoji emoji-id="{emoji_id}">{display}</tg-emoji>'
    text = _EMOJI_MATCH_RE.sub(replace_known, text)
    return _EMOJI_SCAN_RE.sub('', text)

def _protect_custom_emoji(text):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    saved = []

    def hold(match):
        token = f'ZXQ3MH{len(saved)}QXZ'
        saved.append((token, match.group(0)))
        return token
    return (_CUSTOM_EMOJI_TAG_RE.sub(hold, text), saved)

def _restore_tokens(text, saved):
    for token, value in saved:
        text = text.replace(token, value)
    return text

_MD_ESCAPABLE = set(string.punctuation)
_MD_MARKERS = (('||', 'tg-spoiler'), ('__', 'u'), ('**', 'b'), ('*', 'b'), ('_', 'i'), ('~', 's'))
_MD_CUSTOM_EMOJI_AT_RE = re.compile(r'!\[([^\]]*)\]\(tg://emoji\?id=(\d+)\)')
_TG_EMOJI_AT_RE = re.compile(r'<tg-emoji\b[^>]*>.*?</tg-emoji>', re.S)

def _md_unescape(value):
    return re.sub('\\\\([' + re.escape(string.punctuation) + '])', r'\1', value)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _md_find(text, token, start):
    """Position of the next unescaped token (custom emoji tags are skipped), or -1."""
    i = start
    while i < len(text):
        if text[i] == '\\':
            i += 2
            continue
        tag = _TG_EMOJI_AT_RE.match(text, i)
        if tag:
            i = tag.end()
            continue
        if text.startswith(token, i):
            return i
        i += 1
    return -1

def _md_code_text(value):
    value = _CUSTOM_EMOJI_HTML_RE.sub(lambda m: m.group(1), value)
    return _html.escape(_md_unescape(value), quote=False)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _md_inline(text):
    """Convert MarkdownV2 to inline HTML. Newlines are kept; _blockify lays them out."""
    out = []
    stack = []
    i, size = 0, len(text)
    while i < size:
        char = text[i]
        tag = _TG_EMOJI_AT_RE.match(text, i)
        if tag:
            out.append(tag.group(0))
            i = tag.end()
            continue
        if char == '\\' and i + 1 < size and text[i + 1] in _MD_ESCAPABLE:
            out.append(_html.escape(text[i + 1], quote=False))
            i += 2
            continue
        if text.startswith('```', i):
            end = _md_find(text, '```', i + 3)
            if end != -1:
                body = text[i + 3:end]
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                lang = re.match(r'([A-Za-z0-9_+-]*)\n', body)
                cls = ''
                if lang:
                    body = body[lang.end():]
                    if lang.group(1):
                        cls = f' class="language-{lang.group(1)}"'
                out.append(f'<pre><code{cls}>{_md_code_text(body)}</code></pre>')
                i = end + 3
                continue
        if char == '`':
            end = _md_find(text, '`', i + 1)
            if end != -1:
                out.append(f'<code>{_md_code_text(text[i + 1:end])}</code>')
                i = end + 1
                continue
        emoji = _MD_CUSTOM_EMOJI_AT_RE.match(text, i)
        if emoji:
            out.append(f'<tg-emoji emoji-id="{emoji.group(2)}">{emoji.group(1)}</tg-emoji>')
            i = emoji.end()
            continue
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if char == '[':
            middle = _md_find(text, '](', i + 1)
            end = _md_find(text, ')', middle + 2) if middle != -1 else -1
            if end != -1 and '\n' not in text[middle:end]:
                url = _html.escape(_md_unescape(text[middle + 2:end]), quote=True)
                out.append(f'<a href="{url}">{_md_inline(text[i + 1:middle])}</a>')
                i = end + 1
                continue
        for token, name in _MD_MARKERS:
            if not text.startswith(token, i):
                continue
            opened = next((k for k in range(len(stack) - 1, -1, -1) if stack[k][0] == token), None)
            if opened is not None:
                inner = stack[opened + 1:]
                out.extend(f'</{n}>' for _, n in reversed(inner))
                out.append(f'</{name}>')
                del stack[opened]
                out.extend(f'<{n}>' for _, n in inner)
            elif _md_find(text, token, i + len(token)) != -1:
                stack.append((token, name))
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                out.append(f'<{name}>')
            else:
                out.append(token)
            i += len(token)
            break
        else:
            out.append(_html.escape(char, quote=False))
            i += 1
    out.extend(f'</{n}>' for _, n in reversed(stack))
    return ''.join(out)

_RICH_INLINE_TAGS = {'b', 'strong', 'i', 'em', 'u', 'ins', 's', 'strike', 'del', 'code', 'mark', 'sub', 'sup', 'tg-spoiler', 'a', 'tg-emoji', 'tg-time', 'tg-math', 'tg-button', 'tg-reference', 'span', 'br', 'cite', 'input'}
_RICH_BLOCK_TAGS = {'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'ul', 'ol', 'li', 'figure', 'figcaption', 'details', 'summary', 'blockquote', 'aside', 'pre', 'table', 'caption', 'tr', 'th', 'td', 'footer', 'hr', 'img', 'video', 'audio', 'tg-document', 'tg-map', 'tg-collage', 'tg-slideshow', 'tg-button-row', 'tg-math-block'}
_RICH_VOID_TAGS = {'br', 'hr', 'img', 'input', 'tg-map'}
_RICH_TOKEN_RE = re.compile(r'<(/?)([A-Za-z][A-Za-z0-9-]*)((?:\s+[^\s<>"\'=/]+(?:\s*=\s*(?:"[^"]*"|\'[^\']*\'|[^\s<>"\']+))?)*)\s*(/?)>')
_RICH_ENTITY_RE = re.compile(r'&(?!(?:lt|gt|amp|quot|apos|nbsp|hellip|mdash|ndash|lsquo|rsquo|ldquo|rdquo|#\d+|#x[0-9A-Fa-f]+);)')

def _rich_text_chunk(value):
    return _RICH_ENTITY_RE.sub('&amp;', value).replace('<', '&lt;').replace('>', '&gt;')

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _rich_parse(value):
    """Parse into a balanced tree. Unknown tags and stray '<' stay visible as text."""
    root = ['', '', []]
    stack = [root]
    cursor = 0
    for match in _RICH_TOKEN_RE.finditer(value):
        closing, name, attrs, selfclosing = match.groups()
        name = name.lower()
        if name not in _RICH_INLINE_TAGS and name not in _RICH_BLOCK_TAGS:
            continue
        if match.start() > cursor:
            stack[-1][2].append(_rich_text_chunk(value[cursor:match.start()]))
        cursor = match.end()
        if closing:
            for depth in range(len(stack) - 1, 0, -1):
                if stack[depth][0] == name:
                    del stack[depth:]
                    break
        else:
            node = [name, attrs, []]
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            stack[-1][2].append(node)
            if name not in _RICH_VOID_TAGS and not selfclosing:
                stack.append(node)
    if cursor < len(value):
        stack[-1][2].append(_rich_text_chunk(value[cursor:]))
    return root[2]

def _rich_render(node):
    """Serialize a node exactly as parsed."""
    if isinstance(node, str):
        return node
    name, attrs, children = node
    if name in _RICH_VOID_TAGS:
        return f'<{name}{attrs}/>'
    return f'<{name}{attrs}>' + ''.join(_rich_render(c) for c in children) + f'</{name}>'

def _rich_has_block(node):
    return not isinstance(node, str) and (node[0] in _RICH_BLOCK_TAGS or any(_rich_has_block(c) for c in node[2]))

def _rich_visible(value):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return bool(re.search(r'<(?:tg-emoji|tg-button|tg-math|input)\b', value)) or bool(re.sub(r'<[^>]*>|\s|&nbsp;', '', value))

def _rich_lines(nodes, wrappers=()):
    """Split inline nodes on newlines, closing and reopening formatting on every line."""
    lines = ['']
    for node in nodes:
        if isinstance(node, str):
            parts = node.split('\n')
            lines[-1] += parts[0]
            lines.extend(parts[1:])
        elif node[0] == 'br':
            lines.append('')
        elif node[0] in ('tg-emoji', 'tg-button', 'tg-time', 'tg-math') or node[0] in _RICH_VOID_TAGS:
            lines[-1] += _rich_render(node).replace('\n', ' ')
        else:
            inner = _rich_lines(node[2])
            wrapped = [f'<{node[0]}{node[1]}>{part}</{node[0]}>' if _rich_visible(part) else part for part in inner]
            lines[-1] += wrapped[0]
            lines.extend(wrapped[1:])
    return lines

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _rich_wrap(value, wrappers):
    for name, attrs in reversed(wrappers):
        value = f'<{name}{attrs}>{value}</{name}>'
    return value

def _rich_blocks(nodes, wrappers=(), bullets=False):
    """Lay out parsed nodes as Rich blocks; every top-level line becomes its own block."""
    out, run, items = [], [], []

    def flush_items():
        if items:
            out.append('<ul>' + ''.join(f'<li><p>{item}</p></li>' for item in items) + '</ul>')
            items.clear()

    def flush_run():
        if not run:
            return
        for line in _rich_lines(run):
            line = line.strip()
            if not _rich_visible(line):
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                continue
            bullet = re.match(r'^[-*•]\s+(.+)$', line) if bullets else None
            if bullet:
                items.append(_rich_wrap(bullet.group(1), wrappers))
            else:
                flush_items()
                out.append(f'<p>{_rich_wrap(line, wrappers)}</p>')
        flush_items()
        run.clear()
    for node in nodes:
        if not _rich_has_block(node):
            run.append(node)
            continue
        flush_run()
        name, attrs, children = node
        if name not in _RICH_BLOCK_TAGS:
            out.append(_rich_blocks(children, (*wrappers, (name, attrs)), bullets))
        elif name == 'p':
            out.append(_rich_blocks(children, wrappers, bullets))
        elif name in ('blockquote', 'aside'):
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            if any(_rich_has_block(c) for c in children):
                body = _rich_blocks(children, wrappers, bullets)
            else:
                lines = _rich_lines(children)
                while lines and not _rich_visible(lines[0]):
                    lines.pop(0)
                while lines and not _rich_visible(lines[-1]):
                    lines.pop()
                body = '<br>'.join(_rich_wrap(x, wrappers) if _rich_visible(x) else '' for x in lines)
            if body:
                out.append(f'<{name}{attrs}>{body}</{name}>')
        elif name == 'details':
            summary = ''.join(_rich_render(c) for c in children if not isinstance(c, str) and c[0] == 'summary')
            rest = [c for c in children if isinstance(c, str) or c[0] != 'summary']
            out.append(f'<details{attrs}>{summary}{_rich_blocks(rest, wrappers, bullets)}</details>')
        elif name in ('pre', 'img', 'hr', 'tg-map'):
            out.append(_rich_render(node))
        else:
            out.append(_rich_render(node).replace('\n', ' '))
    flush_run()
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return ''.join(out)

def _markdown_v2_inline(value):
    return _md_inline(_emoji_to_custom_text(str(value or '')))

def _markdown_to_rich_html(value):
    text = _markdown_v2_inline(str(value or '').replace('\r\n', '\n'))
    return _rich_blocks(_rich_parse(text), bullets=True) or '<p></p>'

def _plain_to_rich_html(value):
    parts = []
    text = _emoji_to_custom_text(str(value or '').replace('\r\n', '\n'))
    cursor = 0
    for match in _CUSTOM_EMOJI_TAG_RE.finditer(text):
        parts.append(_html.escape(text[cursor:match.start()], quote=False))
        parts.append(match.group(0))
        cursor = match.end()
    parts.append(_html.escape(text[cursor:], quote=False))
    return _rich_blocks(_rich_parse(''.join(parts))) or '<p></p>'

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _to_rich_html(value, parse_mode=None):
    mode = (parse_mode or '').lower()
    if mode in {'markdownv2', 'markdown'}:
        return _markdown_to_rich_html(value)
    if mode == 'html':
        return _normalize_rich_html(value)
    return _plain_to_rich_html(value)

def _normalize_rich_html(value):
    text = _emoji_to_custom_text(str(value or '').replace('\r\n', '\n'))
    return _rich_blocks(_rich_parse(text)) or '<p></p>'

def _plain_button_label(value):
    text = str(value or '')
    text = _CUSTOM_EMOJI_TAG_RE.sub('', text)
    text = _EMOJI_MATCH_RE.sub('', text)
    text = _EMOJI_SCAN_RE.sub('', text)
    return re.sub('\\s{2,}', ' ', text).strip()

def _button_style(text, action=None):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    val = f'{text or ''} {action or ''}'.lower()
    if any((x in val for x in ('delete', 'remove', 'cancel', 'ban', 'block', 'stop', 'exit', 'close', 'reset', 'حذف', 'إلغاء', 'الغاء', 'حظر', 'إيقاف', 'إيقاف', 'خروج', 'إغلاق', 'الغلق', 'تصفير', 'no_', '_cancel', '_stop'))):
        return 'danger'
    if any((x in val for x in ('confirm', 'accept', 'yes', 'buy', 'pay', 'subscribe', 'start', 'add', 'save', 'done', 'activate', 'join', 'continue', 'تأكيد', 'موافق', 'نعم', 'شراء', 'دفع', 'اشتراك', 'بدء', 'إضافة', 'حفظ', 'تفعيل', 'انضمام', 'متابعة', '_yes', '_add'))):
        return 'success'
    return 'primary'

def _button_icon_key(text, callback_data=None, url=None):
    val = f'{text or ''} {callback_data or ''} {url or ''}'.lower()
    if url or any((x in val for x in ('link', 'url', 'رابط', 'قناة', 'channel'))):
        return 'link2'
    if any((x in val for x in ('delete', 'remove', 'trash', 'حذف', 'مسح'))):
        return 'trash'
    if any((x in val for x in ('cancel', 'close', 'stop', 'إلغاء', 'الغاء', 'إغلاق', 'اغلاق', 'إيقاف'))):
        return 'redx'
    if any((x in val for x in ('music', 'play', 'تشغيل', 'ميوزك', 'اغنيه', 'أغنية', 'song'))):
        return 'music2'
    if any((x in val for x in ('protect', 'shield', 'حماية', 'حمايه', 'guard'))):
        return 'pack_shield_1'
    if any((x in val for x in ('admin', 'setting', 'إعداد', 'اعداد', 'أدمن', 'ادمن'))):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return 'cogwheel'
    if any((x in val for x in ('help', 'info', 'معلومات', 'مساعدة', 'مساعده', 'أوامر', 'اوامر'))):
        return 'info_box'
    if any((x in val for x in ('back', 'رجوع', 'التالي', 'next', 'nav'))):
        return 'arrow_next'
    if any((x in val for x in ('yes', 'confirm', 'تأكيد', 'موافق', 'حفظ', 'save', 'start', 'بدء'))):
        return 'check'
    if any((x in val for x in ('ban', 'block', 'حظر', 'كتم'))):
        return 'ban_on'
    if any((x in val for x in ('user', 'profile', 'عضو', 'مستخدم', 'شخص', 'المطور'))):
        return 'smile'
    if any((x in val for x in ('game', 'لعبة', 'العاب', 'ألعاب'))):
        return 'gamepad'
    return 'info_box'

def btn(text, style='primary', icon=None, **kw):
    """Single normalization point for every button sent through reply_markup."""
    style = style if style in {'primary', 'success', 'danger'} else _button_style(text, kw.get('callback_data'))
    key = icon if icon in E else _button_icon_key(text, kw.get('callback_data'), kw.get('url'))
    if key not in E:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        key = 'info_box' if 'info_box' in E else next(iter(E))
    data = {'text': _plain_button_label(text) or '•', 'style': style, 'icon_custom_emoji_id': E[key]}
    data.update(kw)
    return data

def _object_dict(value):
    if isinstance(value, dict):
        return dict(value)
    if isinstance(value, str):
        try:
            return json.loads(value)
        except Exception:
            return {'text': value}
    if hasattr(value, 'to_json'):
        try:
            return json.loads(value.to_json())
        except Exception:
            pass
    if hasattr(value, 'to_dict'):
        try:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            result = value.to_dict()
            if isinstance(result, dict):
                for key in ('text', 'style', 'icon_custom_emoji_id', 'callback_data', 'url', 'web_app', 'login_url', 'switch_inline_query', 'switch_inline_query_current_chat', 'switch_inline_query_chosen_chat', 'copy_text', 'pay', 'request_contact', 'request_location', 'request_poll', 'request_users', 'request_chat'):
                    field = getattr(value, key, None)
                    if field is not None:
                        result[key] = field
                return result
        except Exception:
            pass
    if hasattr(value, '__dict__'):
        return {k: v for k, v in vars(value).items() if not k.startswith('_') and v is not None}
    return {}

def _normalize_button_payload(value):
    item = _object_dict(value)
    if not item:
        return value
    text = item.get('text', '')
    existing_style = item.get('style')
    action = item.get('callback_data') or item.get('url') or item.get('web_app') or item.get('copy_text')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    style = existing_style if existing_style in {'primary', 'success', 'danger'} else _button_style(text, action)
    semantic = _button_style(text, action)
    if semantic != 'primary':
        style = semantic
    icon_id = item.get('icon_custom_emoji_id')
    valid_ids = set(E.values())
    if icon_id not in valid_ids:
        icon_id = E[_button_icon_key(text, action, item.get('url'))]
    extras = {k: v for k, v in item.items() if k not in {'text', 'style', 'icon_custom_emoji_id'}}
    return btn(text, style=style, icon=next((k for k, v in E.items() if v == icon_id), None), **extras)

def _markup_payload(markup):
    if markup is None:
        return None
    # to_json/to_dict already uses the right field name; never add the other one.
    value = _object_dict(markup)
    if not value:
        return None
    for field in ('inline_keyboard', 'keyboard'):
        rows = value.get(field)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if rows is None:
            continue
        normalized_rows = []
        for row in rows:
            if isinstance(row, (str, dict)) or not isinstance(row, (list, tuple)):
                row = [row]
            normalized_rows.append([_normalize_button_payload(button) for button in row])
        value[field] = normalized_rows
    return value

def _rich_payload(chat_id=None, rich_html=None, reply_markup=None, media=None, **options):
    rich_message = {'html': _normalize_rich_html(rich_html)}
    if media:
        rich_message['media'] = media
    payload = {'rich_message': rich_message}
    if chat_id is not None:
        payload['chat_id'] = chat_id
    if reply_markup is not None:
        normalized = _markup_payload(reply_markup)
        if normalized is not None:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            payload['reply_markup'] = normalized
    payload.update({k: v for k, v in options.items() if v is not None and k in _ALLOWED_RICH_OPTIONS})
    return payload

def _api_error_text(data):
    return str(data.get('description') or data.get('error_code') or 'Telegram API request failed')

def rich_api(method, params, files=None, timeout=30):
    """Call Bot API using JSON; multipart requests JSON-encode nested rich fields."""
    url = f'https://api.telegram.org/bot{TELEGRAM_TOKEN}/{method}'
    params = dict(params)
    for attempt in range(3):
        if files:
            for item in files.values():
                if hasattr(item[1], 'seek'):
                    item[1].seek(0)
            data = {k: json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else str(v) for k, v in params.items()}
            response = requests.post(url, data=data, files=files, timeout=timeout)
        else:
            response = requests.post(url, json=params, timeout=timeout)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            result = response.json()
        except ValueError:
            raise RuntimeError(f'Telegram returned a non-JSON response (HTTP {response.status_code})') from None
        if result.get('ok'):
            return result.get('result')
        wait = (result.get('parameters') or {}).get('retry_after')
        if wait and wait <= 30 and attempt < 2:
            time.sleep(wait)
            continue
        if 'BUTTON_USER_PRIVACY_RESTRICTED' in str(result.get('description')) and params.get('reply_markup', {}).get('inline_keyboard'):
            rows = [[b for b in row if not str(b.get('url', '')).startswith('tg://user')] for row in params['reply_markup']['inline_keyboard']]
            params['reply_markup'] = {'inline_keyboard': [row for row in rows if row]}
            continue
        break
    description = _api_error_text(result)
    if method == 'sendRichMessage' and (not files) and (not params.get('rich_message', {}).get('media')) and re.search('method.{0,20}(not found|unknown|unsupported)', description, re.I):
        logger.warning('sendRichMessage unavailable; using the documented sendMessage compatibility fallback')
        fallback = {k: v for k, v in params.items() if k != 'rich_message'}
        fallback['text'] = _rich_fallback_text(params.get('rich_message', {}).get('html', ''))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        fallback['parse_mode'] = 'HTML'
        if 'reply_markup' in fallback:
            fallback['reply_markup'] = _drop_button_extensions(fallback['reply_markup'])
        response = requests.post(f'https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage', json=fallback, timeout=timeout)
        old_result = response.json()
        if old_result.get('ok'):
            return old_result.get('result')
        raise RuntimeError(_api_error_text(old_result))
    raise RuntimeError(description)

def _rich_fallback_text(value):
    text = str(value or '').replace('<br>', '\n')
    text = re.sub('</?(?:p|h[1-6]|ul|ol|li|figure|figcaption|details|summary|aside|footer|hr|tg-button-row)\\b[^>]*>', '\n', text, flags=re.I)
    text = re.sub('</?tg-button\\b[^>]*>', '', text, flags=re.I)
    text = re.sub('</?(?:strong|em|ins|strike|del)\\b[^>]*>', lambda m: {'strong': 'b', 'em': 'i', 'ins': 'u', 'strike': 's', 'del': 's'}.get(re.match('</?([a-z]+)', m.group(0), re.I).group(1).lower(), ''), text, flags=re.I)
    text = re.sub('</?(?:b|i|u|s|code|pre|a|tg-spoiler|tg-emoji|blockquote)\\b[^>]*>', lambda m: m.group(0), text, flags=re.I)
    text = re.sub('<(?!/?(?:b|i|u|s|code|pre|a|tg-spoiler|tg-emoji|blockquote)\\b)[^>]*>', '', text, flags=re.I)
    text = re.sub('[ \\t]{2,}', ' ', text)
    text = re.sub('\\n{3,}', '\n\n', text)
    return text.strip()

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _drop_button_extensions(value):
    if isinstance(value, dict):
        return {k: _drop_button_extensions(v) for k, v in value.items() if k not in {'style', 'icon_custom_emoji_id'}}
    if isinstance(value, list):
        return [_drop_button_extensions(v) for v in value]
    return value

class _RichResult:

    def __init__(self, value):
        value = value if isinstance(value, dict) else {}
        self.message_id = value.get('message_id')
        self.chat = type('ChatRef', (), {'id': (value.get('chat') or {}).get('id')})()
        self.date = value.get('date')
        self.from_user = value.get('from')
        self.raw = value

def _result_obj(value):
    if isinstance(value, dict):
        try:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            message_class = getattr(types, 'Message', None)
            if message_class is not None and hasattr(message_class, 'de_json'):
                parsed = message_class.de_json(json.dumps(value, ensure_ascii=False))
                if parsed is not None:
                    return parsed
        except Exception:
            pass
        return _RichResult(value)
    return value

def _rich_send(chat_id, text, parse_mode=None, reply_markup=None, media=None, files=None, **kwargs):
    reply_to = kwargs.pop('reply_to_message_id', None)
    allow_without = kwargs.pop('allow_sending_without_reply', None)
    timeout = kwargs.pop('timeout', None)
    kwargs.pop('entities', None)
    kwargs.pop('caption_entities', None)
    disable_preview = kwargs.pop('disable_web_page_preview', None)
    if reply_to is not None and 'reply_parameters' not in kwargs:
        rp = {'message_id': reply_to}
        rp['allow_sending_without_reply'] = True if allow_without is None else bool(allow_without)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        kwargs['reply_parameters'] = rp
    if disable_preview is not None:
        kwargs.setdefault('link_preview_options', {'is_disabled': bool(disable_preview)})
    payload = _rich_payload(chat_id, _to_rich_html(text, parse_mode), reply_markup, media, **kwargs)
    result = rich_api('sendRichMessage', payload, files=files, timeout=timeout or 30)
    obj = _result_obj(result)
    return obj

def send_rich_text(chat_id, text, *args, **kwargs):
    if args:
        positional = ('parse_mode', 'entities', 'disable_web_page_preview', 'disable_notification', 'protect_content', 'reply_to_message_id', 'allow_sending_without_reply', 'reply_markup', 'timeout', 'message_thread_id')
        for name, value in zip(positional, args):
            kwargs.setdefault(name, value)
    parse_mode = kwargs.pop('parse_mode', None)
    reply_markup = kwargs.pop('reply_markup', None)
    return _rich_send(chat_id, text, parse_mode=parse_mode, reply_markup=reply_markup, **kwargs)

def reply_rich_text(message, text, *args, **kwargs):
    chat = getattr(message, 'chat', None)
    chat_id = getattr(chat, 'id', None)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if chat_id is None:
        raise ValueError('reply_rich_text requires a message with chat.id')
    kwargs.setdefault('reply_to_message_id', getattr(message, 'message_id', None))
    return send_rich_text(chat_id, text, *args, **kwargs)

def edit_rich_text(text, chat_id=None, message_id=None, *args, **kwargs):
    if chat_id is None:
        chat_id = kwargs.pop('chat_id', None)
    if message_id is None:
        message_id = kwargs.pop('message_id', None)
    parse_mode = kwargs.pop('parse_mode', None)
    reply_markup = kwargs.pop('reply_markup', None)
    kwargs.pop('entities', None)
    kwargs.pop('disable_web_page_preview', None)
    kwargs.pop('timeout', None)
    payload = _rich_payload(chat_id, _to_rich_html(text, parse_mode), reply_markup, **kwargs)
    if message_id is not None:
        payload['message_id'] = message_id
    try:
        result = rich_api('editMessageText', payload)
    except Exception as exc:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if 'message is not modified' in str(exc).lower():
            return None
        raise
    return _result_obj(result) if isinstance(result, dict) else result

def _media_block(media_type, media_id, caption_html=''):
    kind = {'photo': 'photo', 'video': 'video', 'animation': 'video', 'audio': 'audio', 'voice': 'audio', 'document': 'document'}.get(media_type, 'document')
    src = f'tg://{kind}?id={media_id}'
    tag = {'photo': f'<img src="{src}"/>', 'video': f'<video src="{src}"></video>', 'audio': f'<audio src="{src}"></audio>', 'document': f'<tg-document src="{src}"></tg-document>'}[kind]
    # The caption follows the media as normal blocks: figcaption holds inline text only.
    return f'<figure>{tag}</figure>{caption_html}'

def _find_file_id(value):
    if isinstance(value, dict):
        if isinstance(value.get('file_id'), str):
            return value['file_id']
        value = list(value.values())
    if isinstance(value, list):
        for item in reversed(value):
            found = _find_file_id(item)
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            if found:
                return found
    return None

def _remember_rich_media(chat_id, message_id, media_type, source_ref, result):
    """Keep a reusable reference so later caption edits do not drop the media."""
    reference = None
    if isinstance(source_ref, str) and not source_ref.startswith('attach://'):
        reference = source_ref
    elif isinstance(result, dict):
        reference = _find_file_id(result.get('rich_message') or result.get(media_type))
    if reference:
        _RICH_MEDIA_CACHE[chat_id, message_id] = {'type': media_type, 'media': reference}
    else:
        _RICH_MEDIA_CACHE.pop((chat_id, message_id), None)

def _media_source(source, media_id):
    files = {}
    owned = []
    if hasattr(source, 'read'):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            source.seek(0)
        except Exception:
            pass
        name = os.path.basename(getattr(source, 'name', 'upload.bin')) or 'upload.bin'
        mime = 'application/octet-stream'
        try:
            import mimetypes
            mime = mimetypes.guess_type(name)[0] or mime
        except Exception:
            pass
        files[media_id] = (name, source, mime)
        return (f'attach://{media_id}', files, owned)
    if isinstance(source, (bytes, bytearray)):
        files[media_id] = (f'{media_id}.bin', bytes(source), 'application/octet-stream')
        return (f'attach://{media_id}', files, owned)
    if isinstance(source, str) and os.path.isfile(source):
        fh = open(source, 'rb')
        owned.append(fh)
        import mimetypes
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        files[media_id] = (os.path.basename(source), fh, mimetypes.guess_type(source)[0] or 'application/octet-stream')
        return (f'attach://{media_id}', files, owned)
    return (source, files, owned)

def _native_reply_markup(markup):
    """Serialize reply keyboards with Bot API fields, without converting them to inline buttons."""
    value = _object_dict(markup)
    if not value:
        return None
    raw_rows = value.get('keyboard')
    if raw_rows is not None:
        allowed_markup = {'is_persistent', 'resize_keyboard', 'one_time_keyboard', 'input_field_placeholder', 'selective'}
        result = {key: value[key] for key in allowed_markup if value.get(key) is not None}
        allowed_button = {'text', 'style', 'icon_custom_emoji_id', 'request_users', 'request_chat', 'request_contact', 'request_location', 'request_poll', 'web_app'}
        rows = []
        for row in raw_rows:
            buttons = row if isinstance(row, (list, tuple)) else [row]
            normalized = []
            for button in buttons:
                item = {'text': button} if isinstance(button, str) else _object_dict(button)
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                item = _normalize_button_payload(item)
                clean = {key: item[key] for key in allowed_button if item.get(key) is not None}
                if clean.get('text'):
                    normalized.append(clean)
            if normalized:
                rows.append(normalized)
        result['keyboard'] = rows
        return result
    allowed_control = {'remove_keyboard', 'force_reply', 'input_field_placeholder', 'selective'}
    return {key: value[key] for key in allowed_control if value.get(key) is not None}

def send_native_message(chat_id, text, reply_markup=None, parse_mode=None, timeout=30):
    """Send a message carrying a reply keyboard (or its removal) as a Rich Message."""
    return send_rich_text(chat_id, text, parse_mode=parse_mode, reply_markup=reply_markup, timeout=timeout)

def _send_rich_media(chat_id, media_type, source, caption=None, parse_mode=None, reply_markup=None, **kwargs):
    media_id = 'm1'
    source_ref, files, owned = _media_source(source, media_id)
    input_type = 'animation' if media_type == 'animation' else media_type
    media_obj = {'type': input_type, 'media': source_ref}
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    for key in ('title', 'performer', 'duration', 'width', 'height', 'supports_streaming', 'has_spoiler'):
        if key in kwargs and kwargs[key] is not None:
            media_obj[key] = kwargs.pop(key)
    caption_html = _to_rich_html(caption, parse_mode) if caption else ''
    rich_html = _media_block(media_type, media_id, caption_html)
    reply_to = kwargs.pop('reply_to_message_id', None)
    allow_without = kwargs.pop('allow_sending_without_reply', None)
    if reply_to is not None and 'reply_parameters' not in kwargs:
        rp = {'message_id': reply_to}
        if allow_without is not None:
            rp['allow_sending_without_reply'] = bool(allow_without)
        kwargs['reply_parameters'] = rp
    payload = _rich_payload(chat_id, rich_html, reply_markup, [{'id': media_id, 'media': media_obj}], **kwargs)
    try:
        result = rich_api('sendRichMessage', payload, files=files or None)
    finally:
        for fh in owned:
            try:
                fh.close()
            except Exception:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                pass
    obj = _result_obj(result)
    if getattr(obj, 'message_id', None) is not None:
        _remember_rich_media(chat_id, obj.message_id, input_type, source_ref, result)
    return obj

def send_rich_media_photo(chat_id, photo, *args, **kwargs):
    caption = kwargs.pop('caption', args[0] if args else None)
    parse_mode = kwargs.pop('parse_mode', None)
    reply_markup = kwargs.pop('reply_markup', None)
    return _send_rich_media(chat_id, 'photo', photo, caption, parse_mode, reply_markup, **kwargs)

def send_rich_media_video(chat_id, video, *args, **kwargs):
    caption = kwargs.pop('caption', args[0] if args else None)
    parse_mode = kwargs.pop('parse_mode', None)
    reply_markup = kwargs.pop('reply_markup', None)
    return _send_rich_media(chat_id, 'video', video, caption, parse_mode, reply_markup, **kwargs)

def send_rich_media_audio(chat_id, audio, *args, **kwargs):
    caption = kwargs.pop('caption', args[0] if args else None)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    parse_mode = kwargs.pop('parse_mode', None)
    reply_markup = kwargs.pop('reply_markup', None)
    return _send_rich_media(chat_id, 'audio', audio, caption, parse_mode, reply_markup, **kwargs)

def send_rich_media_document(chat_id, document, *args, **kwargs):
    caption = kwargs.pop('caption', args[0] if args else None)
    parse_mode = kwargs.pop('parse_mode', None)
    reply_markup = kwargs.pop('reply_markup', None)
    return _send_rich_media(chat_id, 'document', document, caption, parse_mode, reply_markup, **kwargs)

def send_rich_media_animation(chat_id, animation, *args, **kwargs):
    caption = kwargs.pop('caption', args[0] if args else None)
    parse_mode = kwargs.pop('parse_mode', None)
    reply_markup = kwargs.pop('reply_markup', None)
    return _send_rich_media(chat_id, 'animation', animation, caption, parse_mode, reply_markup, **kwargs)

def edit_rich_caption(caption, chat_id=None, message_id=None, *args, **kwargs):
    if chat_id is None:
        chat_id = kwargs.pop('chat_id', None)
    if message_id is None:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        message_id = kwargs.pop('message_id', None)
    parse_mode = kwargs.pop('parse_mode', None)
    reply_markup = kwargs.pop('reply_markup', None)
    kwargs.pop('caption_entities', None)
    kwargs.pop('entities', None)
    kwargs.pop('timeout', None)
    cached = _RICH_MEDIA_CACHE.get((chat_id, message_id))
    if cached:
        media_id = 'm1'
        media = [{'id': media_id, 'media': {'type': cached['type'], 'media': cached['media']}}]
        html_text = _media_block(cached['type'], media_id, _to_rich_html(caption, parse_mode))
        payload = _rich_payload(chat_id, html_text, reply_markup, media, **kwargs)
        payload['message_id'] = message_id
        result = rich_api('editMessageText', payload)
        return _result_obj(result) if isinstance(result, dict) else result
    return edit_rich_text(caption, chat_id, message_id, parse_mode=parse_mode, reply_markup=reply_markup, **kwargs)

def edit_rich_reply_markup(chat_id, message_id, reply_markup=None):
    """Update or remove a keyboard after normalizing every button for Bot API."""
    payload = {'chat_id': chat_id, 'message_id': message_id}
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if reply_markup is not None:
        normalized = _markup_payload(reply_markup)
        if normalized is not None:
            payload['reply_markup'] = normalized
    return rich_api('editMessageReplyMarkup', payload)

def edit_rich_media(media, chat_id=None, message_id=None, *args, **kwargs):
    media_type = str(getattr(media, 'type', 'audio')).lower()
    source = getattr(media, 'media', None)
    caption = getattr(media, 'caption', None)
    parse_mode = getattr(media, 'parse_mode', None)
    reply_markup = kwargs.pop('reply_markup', None)
    media_id = 'm1'
    source_ref, files, owned = _media_source(source, media_id)
    media_obj = {'type': media_type, 'media': source_ref}
    for name in ('title', 'performer', 'duration', 'width', 'height', 'supports_streaming', 'has_spoiler'):
        value = getattr(media, name, None)
        if value is not None:
            media_obj[name] = value
    rich_html = _media_block(media_type, media_id, _to_rich_html(caption, parse_mode) if caption else '')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    payload = _rich_payload(chat_id, rich_html, reply_markup, [{'id': media_id, 'media': media_obj}], **kwargs)
    if message_id is not None:
        payload['message_id'] = message_id
    try:
        result = rich_api('editMessageText', payload, files=files or None)
    finally:
        for fh in owned:
            try:
                fh.close()
            except Exception:
                pass
    obj = _result_obj(result)
    if getattr(obj, 'message_id', None) is not None:
        _remember_rich_media(chat_id, obj.message_id, media_type, source_ref, result)
    return obj
_orig_answer_callback_query = bot.answer_callback_query

def answer_callback_no_emoji(*args, **kwargs):
    if len(args) > 1 and args[1] is not None:
        args = (args[0], _plain_button_label(args[1]), *args[2:])
    elif kwargs.get('text') is not None:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        kwargs['text'] = _plain_button_label(kwargs['text'])
    return _orig_answer_callback_query(*args, **kwargs)
if 'style' not in types.InlineKeyboardButton.__init__.__code__.co_varnames:
    logger.warning('pyTelegramBotAPI is too old for colored buttons; run: pip install -U pyTelegramBotAPI')

def back_btn(target='menu_main'):
    mk = types.InlineKeyboardMarkup()
    mk.row(dbtn('رجوع', 'redx', callback_data=target))
    return mk

def _resolve_photo_source(src):
    return src

def is_group(msg):
    return msg.chat.type in ('group', 'supergroup')

def is_chat_admin(chat_id, user_id):
    try:
        return bot.get_chat_member(chat_id, user_id).status in ('administrator', 'creator')
    except Exception:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return False

def is_developer(user_id):
    return user_id in DEVELOPER_IDS
_EXPLICIT_KEYWORDS = ('porn', 'pornhub', 'xvideos', 'xnxx', 'xxx', 'nsfw', 'hentai', 'nude', 'naked', 'sex tape', 'sextape', 'سكس', 'بورن', 'اباحي', 'إباحي', 'اباحية', 'إباحية', 'جنس', 'عاري', 'عاريه', 'عارية', 'افلام سكس', 'أفلام سكس', 'مقاطع سكس', 'فيديو سكس', 'نيك', 'منيوك')

def contains_explicit_content(text):
    """فحص بسيط لكلمات مفتاحية بتدل على طلب محتوى إباحي/غير لائق."""
    if not text:
        return False
    norm = text.strip().lower()
    return any((kw in norm for kw in _EXPLICIT_KEYWORDS))

def reply_explicit_blocked(msg_or_message):
    reply_rich_text(msg_or_message, f'{ce('ban_on')} *ممنوع تشغيل محتوى إباحي أو غير لائق في البوت\\!*', parse_mode='MarkdownV2')

def admin_block_check(msg):
    """
    يتحقق من وضع الصيانة والحظر — يرجع True لو لازم نوقف التنفيذ.
    المطورين معفيين دايمًا.
    """
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    uid = msg.from_user.id if msg.from_user else None
    if uid and is_developer(uid):
        return False
    dd = load_admin_data()
    if uid and uid in dd.get('banned_users', []):
        reply_rich_text(msg, f'{ce('ban_on')} *تم حظرك من استخدام هذا البوت\\.*', parse_mode='MarkdownV2')
        return True
    if msg.chat.type in ('group', 'supergroup') and msg.chat.id in dd.get('banned_groups', []):
        try:
            bot.leave_chat(msg.chat.id)
        except Exception:
            pass
        return True
    if dd.get('maintenance', False):
        reply_rich_text(msg, f'{ce('compass')} *البوت تحت الصيانة حاليًا، حاول لاحقًا\\.*', parse_mode='MarkdownV2')
        return True
    return False

def _notify_admin_play(chat_id, song_title, via, source_name):
    """يبعت تنبيه للمطور (DEVELOPER_IDS) كل مرة حد يشغل أغنية في الاتصال —
    اسم الجروب + اسم الأغنية + التاريخ + مصدر التشغيل (يوت/اتصال) ومصدر التحميل."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        chat = bot.get_chat(chat_id)
        group_name = getattr(chat, 'title', None) or getattr(chat, 'first_name', None) or str(chat_id)
    except Exception:
        group_name = str(chat_id)
    when = datetime.now().strftime('%Y-%m-%d %H:%M')
    text = f'{ce('music2')} *تشغيل جديد*\n{ce('pack_group_1')} الجروب: `{esc(group_name)}`\n{ce('music2')} الأغنية: `{esc(song_title)}`\n{ce('history')} التاريخ: `{esc(when)}`\n{ce('bolt')} عبر أمر: `{esc(via)}`\n{ce('loading')} مصدر التحميل: `{esc(source_name)}`'
    for dev_id in DEVELOPER_IDS:
        try:
            send_rich_text(dev_id, text, parse_mode='MarkdownV2')
        except Exception as e:
            log_err('_notify_admin_play', e)

def _notify_admin_youtube(chat_id, from_user, query, video_url, source_name, elapsed, status, error_text='', title='', stage_times=None):
    """يبعت للأدمن في الخاص كل تفاصيل طلب «يوت» من الجروب والعضو للمصدر والنتيجة.
    stage_times (اختياري): dict زي {"تحميل": 8.2, "رفع": 3.1} بيتضاف كسطر
    في نفس الرسالة عشان تبان مباشرة من غير الرجوع للوج."""
    try:
        chat = bot.get_chat(chat_id)
        group_name = getattr(chat, 'title', None) or str(chat_id)
    except Exception:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        group_name = str(chat_id)
    user_id = getattr(from_user, 'id', '?')
    user_name = getattr(from_user, 'username', None) or getattr(from_user, 'first_name', None) or str(user_id)
    when = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    result_line = f'{status} خلال {elapsed:.1f} ثانية'
    text = f'{ce('loading')} *طلب يوت جديد*\n{ce('pack_group_1')} الجروب: `{esc(group_name)}`\n{ce('person_add')} العضو: `{esc(user_name)}` \\(ID: `{user_id}`\\)\n{ce('info_box')} البحث/الفيديو: `{esc(query or title or 'غير معروف')}`\n{ce('link2')} الرابط: `{esc(video_url)}`\n{ce('loading')} مصدر التحميل: `{esc(source_name)}`\n{ce('check')} النتيجة: `{esc(result_line)}`\n{ce('history')} الوقت: `{esc(when)}`'
    if stage_times:

        def _fmt(v):
            return f'{v:.1f}ث' if isinstance(v, (int, float)) else str(v)
        breakdown = ' \\| '.join((f'{esc(k)}: {esc(_fmt(v))}' for k, v in stage_times.items()))
        text += f'\n{ce('history')} التفصيل: `{breakdown}`'
    if title and title != query:
        text += f'\n{ce('music2')} العنوان: `{esc(title)}`'
    if error_text:
        text += f'\n{ce('warn')} الخطأ: `{esc(str(error_text)[:500])}`'
    for dev_id in DEVELOPER_IDS:
        try:
            send_rich_text(dev_id, text, parse_mode='MarkdownV2')
        except Exception as e:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            log_err('_notify_admin_youtube', e)
RANK_PERMISSIONS = [('full', 'صلاحية كاملة (زي المشرف)', 'medal'), ('prot_block', 'حظر وكتم وطرد', 'ban_on'), ('prot_locks', 'قفل المحتوى', 'lock'), ('prot_welcome', 'الترحيب والوداع', 'party'), ('prot_replies', 'التحكم في الردود', 'chat'), ('prot_ranks', 'التحكم في الرتب', 'medal')]
RANK_PERMISSION_KEYS = {k for k, _, _ in RANK_PERMISSIONS}

def user_rank_perms(chat_id, user_id):
    """يجمع كل الصلاحيات الممنوحة للعضو من كل الرتب المخصصة اللي معاه
    في الجروب ده (لو عضو في أكتر من رتبة، أي صلاحية مفعّلة في أي رتبة تُحسب)."""
    merged = {k: False for k in RANK_PERMISSION_KEYS}
    for rank in group_ranks.get(chat_id, {}).values():
        if user_id in rank.get('members', set()):
            for k, v in rank.get('perms', {}).items():
                if v:
                    merged[k] = True
    return merged

def _any_rank_perm(chat_id, user_id):
    return any(user_rank_perms(chat_id, user_id).values())

def has_bot_permission_ids(chat_id, user_id, section=None):
    """الأساس الموحّد لكل فحوصات الصلاحيات: أدمن تليجرام حقيقي، أو مطوّر،
    أو عضو معاه رتبة مخصصة بصلاحية 'كاملة'، أو رتبة معاها صلاحية القسم
    المطلوب (section) بالتحديد."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if is_developer(user_id):
        return True
    if is_chat_admin(chat_id, user_id):
        return True
    perms = user_rank_perms(chat_id, user_id)
    if perms.get('full'):
        return True
    if section and perms.get(section):
        return True
    return False

def has_bot_permission(msg, section=None):
    if not msg.from_user:
        return False
    return has_bot_permission_ids(msg.chat.id, msg.from_user.id, section=section)

def require_group_admin(msg, section=None):
    if not is_group(msg):
        reply_rich_text(msg, f'{ce('ban_on')} يعمل داخل المجموعات فقط\\.', parse_mode='MarkdownV2')
        return False
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not has_bot_permission(msg, section=section):
        return False
    return True

def get_target_user(msg):
    if msg.reply_to_message:
        return msg.reply_to_message.from_user
    if msg.entities:
        for ent in msg.entities:
            if ent.type == 'text_mention':
                return ent.user
            if ent.type == 'mention':
                uname = msg.text[ent.offset:ent.offset + ent.length].lstrip('@')
                try:
                    return bot.get_chat(uname)
                except Exception:
                    return None
    return None

def require_target(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    t = get_target_user(msg)
    if not t:
        reply_rich_text(msg, f'{ce('warn')} يجب الرد على رسالة العضو المطلوب\\.', parse_mode='MarkdownV2')
    return t

def remove_emojis_text(text):
    emoji_pat = re.compile('[😀-🙏🌀-🗿🚀-\U0001f6ff🤀-🧿🩰-\U0001faff]+', flags=re.UNICODE)
    return emoji_pat.sub('', text).strip()
MAIN_MENU_TEXT = f'{SEP}\n{ce('bolt')} *「 قـائـمـة أوامـر البـوت 」*\n{ce('eyes')} *اضغط على أي زر لعرض الأوامر*\n{SEP}'
MAIN_MENU_HTML = f'{rce('bolt')} <b>「 قائمة أوامر البوت 」</b>\n{rce('eyes')} اضغط على أي زر لعرض الأوامر'

def main_menu_rich_buttons_html():
    rows = [rich_button_html('اوامر الادمن', callback_data='menu_admin', style='primary'), rich_button_html('أوامر ميوزك', callback_data='menu_play', style='primary'), rich_button_html('اوامر التفعيل', callback_data='menu_activate', style='primary'), rich_button_html('اوامر الحمايه', callback_data='menu_protect', style='primary'), rich_button_html('اوامر اضافيه', callback_data='menu_extra', style='primary'), rich_button_html('الالعاب', callback_data='menu_games', style='primary'), rich_button_html('اغلاق', callback_data='menu_close', style='danger')]
    return ''.join((f'<tg-button-row>{b}</tg-button-row>' for b in rows))

def send_main_menu(chat_id, reply_to_message_id=None):
    """يبعت قائمة الأوامر بستايل تجربه (Rich Message)، ولو السيرفر مش داعمها
    لسه بيرجع تلقائيًا للستايل القديم (InlineKeyboardMarkup) من غير ما ينكسر حاجة.
    ملحوظة: الـ fallback (لو ENABLE_RICH_MESSAGES = False أو Rich Message
    فشلت) بيستخدم main_menu_markup() عشان الأزرار تفضل موجودة في الحالتين."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if ENABLE_RICH_MESSAGES:
        html = MAIN_MENU_HTML + main_menu_rich_buttons_html()
        if send_rich_message(chat_id, html, reply_to_message_id=reply_to_message_id):
            return
    send_rich_text(chat_id, MAIN_MENU_TEXT, parse_mode='MarkdownV2', reply_markup=main_menu_markup(), reply_to_message_id=reply_to_message_id)

def send_main_reply_keyboard(chat_id):
    """كيبورد سفلي قياسي — بيعرض أزرار مميزات البوت (قران/اذكار/شعر/
    اقتباسات/ميمز/اطربني/ايدت) على طول، من غير زرار وسيط 'مميزات البوت'
    المستخدم يضغط عليه الأول. بقية الأوامر (الاوامر / شغل / المالك / إخفاء
    الكيبورد) لسه شغالة عادي لو المستخدم كتبها كنص."""
    try:
        send_native_message(chat_id, '*اختار من الكيبورد بالأسفل:*', parse_mode='MarkdownV2', reply_markup=build_features_menu())
    except Exception as e:
        log_err('send_main_reply_keyboard', e)

def hide_reply_keyboard(chat_id):
    try:
        send_native_message(chat_id, 'تم إخفاء الكيبورد.', reply_markup=types.ReplyKeyboardRemove())
    except Exception as e:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        log_err('hide_reply_keyboard', e)

def edit_to_main_menu(chat_id, message_id):
    if ENABLE_RICH_MESSAGES:
        html = MAIN_MENU_HTML + main_menu_rich_buttons_html()
        if edit_rich_message(chat_id, message_id, html):
            return
    safe_edit(chat_id, message_id, MAIN_MENU_TEXT, main_menu_markup())
ADMIN_TEXT = f'{SEP}\n{ce('cogwheel')} *「 أوامـر الادمـن 」*\n{SEP}\n{ce('trophy')} *إدارة المشرفين:*\n{ce('medal')} *رفع مشرف* — ترقية العضو لمشرف مع اختيار الصلاحيات \\(بالرد\\)\n{ce('medal')} *تنزيل مشرف* — تنزيل المشرف \\(بالرد\\)\n{ce('eyes')} *المشرفين* — عرض قائمة المشرفين\n{ce('robot')} *البوتات* — عرض قائمة البوتات\n{SEP}\n{ce('ribbon')} *الألقاب:*\n{ce('sparkles')} *تعيين لقب \\<اللقب\\>* — تعيين لقب لعضو \\(بالرد\\)\n{ce('trash')} *حذف لقب* — حذف لقب عضو \\(بالرد\\)\n{ce('ribbon')} *لقبي* — عرض لقبك الحالي\n{SEP}\n{ce('graph')} *معلوماتي:*\n{ce('cogwheel')} *صلاحياتي* — عرض صلاحياتك في المجموعة\n{ce('medal')} *رتبتي* — عرض رتبك المخصصة\n{SEP}\n{ce('triangle')} *التحذيرات:*\n{ce('warn')} *تحذير* — تسجيل تحذير للعضو \\(بالرد\\)\n{ce('graph')} *التحذيرات* — عرض تحذيرات العضو \\(بالرد\\)\n{SEP}\n{ce('trash')} *إدارة الرسائل:*\n{ce('trash')} *مسح* — حذف رسالة محددة \\(بالرد\\)\n{ce('trash')} *مسح \\<رقم\\>* — حذف عدد رسائل دفعة واحدة\n{ce('flag_in')} *تثبيت* — تثبيت رسالة \\(بالرد\\)\n{ce('flag_in')} *فض تثبيت* — فض التثبيت\n{SEP}\n{ce('globe2')} *معلومات الجروب* — معلومات المجموعة\n{ce('info_box')} *ايدي / الايدي* — معرفة آيدي العضو والمجموعة\n{SEP}'
PLAY_TEXT = f'{SEP}\n{ce('music')} *「 أوامـر التشـغيل 」* {ce('lightning')}\n{SEP}\n{ce('music2')} *١\\) يوتيوب — تشغيل وتحميل:*\n{ce('music2')} *شغل \\<اسم الأغنية\\>* — بحث وتشغيل مباشر في الاتصال\n{ce('music2')} *يوت \\<اسم الأغنية\\>* — بحث وتحميل من يوتيوب\n{ce('play_btn')} *شغل فيلم \\<اسم الفيلم\\>* — بحث وتشغيل فيلم مجاني/ملكية عامة في الاتصال\n{ce('play_btn')} *تشغيل فيديو \\<اسم أو رابط الفيديو\\>* — تحميل وتشغيل فيديو MP4 في الاتصال\n{SEP}\n{ce('loading')} *٢\\) تيك توك — تحميل:*\n{ce('play_btn')} *تحميل تيك توك فيديو \\<رابط تيك توك\\>* — تحميل فيديو MP4 بدون علامة مائية إذا وفرها المصدر\n{ce('music2')} *شغل \\<رابط تيك توك\\>* — تحميل وتشغيل الصوت مباشرة في الاتصال\n{ce('music2')} *تحميل تيك توك صوت \\<رابط تيك توك\\>* — استخراج الصوت بصيغة MP3\n{SEP}\n{ce('robot')} *٣\\) الحساب المساعد \\(AUTO MUSIC\\):*\n{ce('rocket')} *بيدخل الاتصال تلقائيًا* عند كل أمر تشغيل — من غير أي تدخل يدوي\n{ce('lock2')} *لو كان محظور/مقيّد فى الجروب*، البوت *يحاول يفك حظره تلقائيًا* بنفسه ويعيد المحاولة\n{ce('triangle')} *لو فشل فك الحظر*، هيوصلك تنبيه واضح بالسبب وطريقة الحل\n{ce('lightning')} *بعد انتهاء الأغنية*، يتم اختيار نتيجة عشوائية أخرى من نفس البحث تلقائيًا\n{SEP}\n{ce('robot')} *٤\\) التحدث التلقائي:*\n{ce('verified')} *تفعيل التحدث التلقائي* — تشغيل وضع المحادثة\n{ce('cross')} *الغاء التحدث التلقائي* — إيقاف وضع المحادثة\n{SEP}'
DEV_TEXT = f'{SEP}\n{ce('diamond')} *「 أوامـر المطوريـن 」*\n{SEP}\n{ce('mail')} *اذاعه \\<نص\\>* — رسالة جماعية \\(للمطور فقط\\)\n{ce('graph')} *إحصائيات* — إحصائيات البوت\n{SEP}'
PROTECT_TEXT = f'{SEP}\n{ce('shield')} *「 أوامـر الحمايـة 」*\n{SEP}\n{ce('lightning')} *اختر القسم المطلوب من الأزرار أدناه*\n{SEP}'
BLOCK_TEXT = f'{SEP}\n{ce('ban_on')} *「 حظـر وكتـم وطـرد 」*\n{SEP}\n{ce('ban_on')} *الحظر:*\n{ce('ban_on')} *حظر* — حظر دائم للعضو \\(بالرد\\)\n{ce('ban_off')} *الغاء حظر* — فك الحظر عن العضو \\(بالرد\\)\n{SEP}\n{ce('mute_on')} *الكتم:*\n{ce('mute_on')} *كتم* — كتم العضو \\(بالرد\\)\n{ce('mute_off')} *الغاء كتم* — فك الكتم عن العضو \\(بالرد\\)\n{ce('no_entry')} *تقييد* — منع الوسائط فقط \\(بالرد\\)\n{ce('mute_off')} *الغاء تقييد* — فك التقييد \\(بالرد\\)\n{SEP}\n{ce('kick')} *الطرد:*\n{ce('kick')} *طرد* — طرد بدون حظر دائم \\(بالرد\\)\n{SEP}'
LOCKS_TEXT = f'{SEP}\n{ce('lock')} *「 قفـل المحتـوى 」*\n{SEP}\n{ce('lightning')} *الصيغة: قفل \\<النوع\\> — فتح \\<النوع\\>*\n{SEP}\n{ce('lock2')} *الروابط* — حذف أي رابط يُرسل\n{ce('ribbon')} *الصور* — حذف الصور\n{ce('play_btn')} *الفيديوهات* — حذف الفيديوهات\n{ce('tape')} *الملفات* — حذف الملفات\n{ce('ribbon')} *الملصقات* — حذف الملصقات\n{ce('tape')} *الجيف* — حذف الصور المتحركة\n{ce('arrow_r')} *التوجيه* — حذف الرسائل المعاد توجيهها\n{ce('robot')} *الانلاين* — حذف رسائل البوتات الإنلاين\n{ce('feather')} *التعديل* — حذف أي رسالة معدّلة\n{ce('lightning')} *التكرار* — كتم تلقائي للسبام السريع\n{ce('shield')} *السب* — تفعيل فلتر الشتايم\n{SEP}\n{ce('lock')} *قفل الكل* — تفعيل كل الأقفال دفعة واحدة\n{ce('lock2')} *فتح الكل* — إلغاء كل الأقفال\n{SEP}\n{ce('captcha')} *حماية إضافية \\(جديد\\):*\n{ce('captcha')} *تفعيل الكابتشا / تعطيل الكابتشا* — تحقق رياضي للأعضاء الجدد\n{ce('moon')} *تفعيل الوضع الليلي \\<من\\> \\<الى\\> / تعطيل الوضع الليلي* — قفل تلقائي بالليل\n{ce('bell')} *تفعيل تنبيه التاج / تعطيل تنبيه التاج* — منع سبام المنشن الجماعي\n{ce('approve')} *تفعيل وضع الموافقة / تعطيل وضع الموافقة* — موافقة المشرف على كل طلب انضمام\n{ce('guard')} *تفعيل البوت الحارس / تعطيل البوت الحارس* — حماية من الرشق الجماعي\n{ce('link2')} *رابط المجموعة* — استخراج رابط دعوة المجموعة\n{SEP}'
WELCOME_TEXT = f'{SEP}\n{ce('party')} *「 الترحيـب والـوداع 」*\n{SEP}\n{ce('party')} *إعدادات الترحيب:*\n{ce('party')} *تعيين رسالة الترحيب \\<نص\\>* — نص ترحيب مخصص\n{ce('ribbon')} *تعيين صورة الترحيب* — صورة ترحيب \\(بالرد على صورة\\)\n{ce('ribbon')} *تعيين صورة البوت* — صورة رسالة الترحيب في الخاص \\(للمطور، بالرد على صورة\\)\n{ce('link2')} *تعيين رابط المطور \\<يوزر/رابط\\>* — رابط زرار المطور في رسالة الخاص \\(للمطور فقط\\)\n{ce('ban_off')} *تفعيل الترحيب* — تشغيل رسالة الترحيب\n{ce('cross')} *الغاء الترحيب* — إيقاف رسالة الترحيب\n{ce('eyes')} *ترحيب* — معاينة رسالة الترحيب الحالية\n{SEP}\n{ce('wave')} *إعدادات الوداع:*\n{ce('wave')} *تعيين رسالة الوداع \\<نص\\>* — نص وداع مخصص\n{ce('ban_off')} *تفعيل الوداع* — تشغيل رسالة الوداع\n{ce('cross')} *الغاء الوداع* — إيقاف رسالة الوداع\n{SEP}\n{ce('sparkles')} *المتغيرات المتاحة في النصوص:*\n\\{{الاسم\\}} \\{{اليوزر\\}} \\{{المجموعه\\}} \\{{القوانين\\}} \\{{التاريخ\\}} \\{{الوقت\\}}\n{SEP}'
REPLIES_TEXT = f'{SEP}\n{ce('chat')} *「 الـردود التلقائيـة 」*\n{SEP}\n{ce('verified')} *إضافة ردود:*\n{ce('chat')} *اضف رد عام \\<كلمة\\> \\- \\<رد\\>* — رد عند كتابة الكلمة بالضبط\n{ce('sparkles')} *اضف رد متعدد \\<كلمة\\> \\- \\<رد1\\|رد2\\|رد3\\>* — رد عشوائي من عدة ردود\n{ce('target')} *اضف رد مميز \\<كلمة\\> \\- \\<رد\\>* — يرد على الكلمة حتى لو في جملة\n{ce('chat')} *اضف رد انلاين* — رد بصورة/نص \\+ زرار عند كتابة الكلمة بالضبط \\(مش لو جت في جملة\\) \\(للمطورين فقط\\)\n{SEP}\n{ce('cross')} *حذف الردود:*\n{ce('trash')} *حذف رد \\<كلمة\\>* — حذف رد مخصص\n{ce('trash')} *حذف رد انلاين \\<كلمة\\>* — حذف رد إنلاين \\(للمطورين فقط\\)\n{ce('trash')} *حذف رد انلاين كله 🗑️* — حذف كل الردود الإنلاين في الجروب مرة واحدة \\(للمطورين فقط\\)\n{SEP}\n{ce('eyes')} *ردود* أو *الردود* — عرض كل الردود المضافة \\(العادية والإنلاين مع بعض\\)\n{ce('warn')} *لو حد بعت أمر بصيغة سلاش \\(/كذا\\) مش موجود، البوت بيرد تلقائيًا إنه مش موجود*\n{SEP}'
RANKS_TEXT = f'{SEP}\n{ce('medal')} *「 أوامـر الرتـب 」*\n{SEP}\n{ce('trophy')} *رتب المشرفين:*\n{ce('medal')} *رفع مشرف* — ترقية لمشرف \\(بالرد\\)\n{ce('medal')} *تنزيل مشرف* — تنزيل مشرف \\(بالرد\\)\n{ce('eyes')} *المشرفين* — قائمة المشرفين\n{SEP}\n{ce('sparkles')} *رتب مخصصة:*\n{ce('arrow_r')} *اضف رتبه \\<اسم\\>* — إنشاء رتبة جديدة\n{ce('trash')} *حذف رتبه \\<اسم\\>* — حذف رتبة موجودة\n{ce('cogwheel')} *صلاحيات رتبه \\<اسم\\>* — تحديد تحكم الرتبة في أقسام البوت \\(زي المشرف بس مش أدمن فعلي\\)\n{ce('graph')} *الرتب* — عرض كل الرتب المضافة\n{SEP}\n{ce('bolt')} *استخدام الرتب:*\n{ce('arrow_r')} *ترقيه \\<اسم الرتبة\\>* — إعطاء الرتبة لعضو \\(بالرد\\)\n{ce('arrow_d')} *عزل \\<اسم الرتبة\\>* — إزالة الرتبة من عضو \\(بالرد\\)\n{ce('eyes')} *رتبه \\<اسم الرتبة\\>* — التحقق من رتبة عضو \\(بالرد\\)\n{SEP}'
EXTRA_TEXT = f'{SEP}\n{ce('sparkles')} *「 أوامـر إضافيـة 」*\n{SEP}\n{ce('bell')} *الوقت والتاريخ:*\n{ce('lightning')} *الساعه* — الوقت الحالي بتوقيت مصر\n{ce('flag_in')} *التاريخ* — التاريخ الحالي\n{SEP}\n{ce('tape')} *معلومات المجموعة:*\n{ce('globe2')} *معلومات الجروب* — معلومات المجموعة الكاملة\n{ce('feather')} *القوانين* — عرض قوانين المجموعة\n{ce('lock')} *قفل المجموعه* — منع الكتابة لغير الإدمن\n{ce('lock2')} *فتح المجموعه* — السماح بالكتابة للجميع\n{SEP}\n{ce('mic')} *النطق والترجمة:*\n{ce('mic')} *انطقي \\<نص\\>* — البوت يبعت الرسالة كأنها منه\n{ce('globe2')} *وش يقول؟ \\<لغة\\>* — ترجم رسالة \\(بالرد عليها\\)\n{SEP}\n{ce('smile')} *تسلية:*\n{ce('smile')} *نكتة* — نكتة عشوائية\n{ce('diamond')} *اقتباس* — حكمة أو اقتباس ملهم\n{ce('target')} *عملة* — رمي عملة \\(صورة/كتابة\\)\n{SEP}\n{ce('party')} *زوجني والتسلية:*\n{ce('diamond_ok')} *تتزوجني* — طلب الزواج بالرد على الشخص\n{ce('diamond_ok')} *زواج* — قبول طلب الزواج\n{ce('cross')} *طلاق* — إنهاء الزواج\n{ce('heart_p')} *زوجي* أو *زوجتي* — عرض الشريك\n{ce('ribbon')} *رفع هطف* أو *تنزيل هطف* — بالرد على العضو\n{ce('heart_p')} *رفع بقلبي* أو *تنزيل من قلبي*\n{ce('medal')} *رتب التسليه* — عرض رتب التسلية\n{ce('smile')} *ميمز تيك* — إرسال ميم مصري محفوظ من مخزن تيك توك\n{SEP}'
GAMES_TEXT = f'{SEP}\n{ce('gamepad')} *「 أوامـر الألعـاب 」*\n{SEP}\n{ce('chat')} *ألعاب الكلام:*\n{ce('chat')} *صص* — سؤال صراحة عشوائي (بديل: صراحه)\n{ce('question')} *ف* — فزورة مع حل مخفي (بديل: فزوره)\n{ce('question')} *كت* — سؤال عشوائي متنوع (بديل: اسئله)\n{SEP}\n{ce('target')} *ألعاب الحظ:*\n{ce('target')} *ن* — رمي نرد عشوائي (بديل: نرد)\n{ce('target')} *رو* — اختيار عشوائي (بديل: روليت) \\(بالرد\\)\n{ce('lightning')} *ع* — تدوير عجلة الحظ (بديل: عجلة الحظ)\n{SEP}\n{ce('trophy')} *تحديات:*\n{ce('target')} *تح* — تحدي عشوائي للمجموعة (بديل: تحدي)\n{SEP}\n{ce('gamepad')} *ألعاب ثنائية:*\n{ce('gamepad')} *او* — لعبة إكس أو بين عضوين (بديل: اكس او) \\(لازم لاعب تاني ينضم\\)\n{SEP}'
ACTIVATE_TEXT = f'{SEP}\n{ce('check')} *「 أوامـر التفعـيل 」* {ce('bolt')}\n{SEP}\n{ce('lock2')} *تفعيل الاشتراك الإجباري* — إجبار الأعضاء على الاشتراك بقناة/جروب قبل الكتابة\n{ce('robot')} *تفعيل التحدث التلقائي* — يرد البوت على كل رسالة تلقائيًا\n{ce('ban_on')} *تفعيل منع السب* — حذف الرسائل اللي فيها سب تلقائيًا\n{ce('party')} *تفعيل الترحيب* — رسالة ترحيب تلقائية للأعضاء الجدد\n{ce('wave')} *تفعيل الوداع* — رسالة وداع تلقائية للأعضاء اللي بيسيبوا\n{ce('lock')} *تفعيل الكابتشا* — تحقق إجباري من الأعضاء الجدد\n{ce('moon')} *تفعيل الوضع الليلي \\<HH:MM\\-HH:MM\\>* — قفل المجموعة في وقت محدد\n{ce('ribbon')} *تفعيل تنبيه التاج* — تنبيه عند منشن أحد الأعضاء\n{ce('sparkles')} *تفعيل وضع الموافقة* — موافقة أدمن قبل نشر رسائل الأعضاء\n{ce('shield')} *تفعيل البوت الحارس* — حماية إضافية من السبام والبوتات\n{SEP}'

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.callback_query_handler(func=lambda c: c.data == 'menu_activate')
def cb_menu_activate(call):
    answer_callback_no_emoji(call.id)
    mk = types.InlineKeyboardMarkup(row_width=1)
    mk.row(dbtn('رجوع', 'redx', callback_data='menu_main'))
    safe_edit(call.message.chat.id, call.message.message_id, ACTIVATE_TEXT, mk)

@bot.callback_query_handler(func=lambda c: c.data == 'start_play')
def cb_start_play(call):
    """زرار 'أوامر ميوزك' كما يظهر من رسالة الترحيب الخاص (/start) — بيعرض نفس
    محتوى أوامر التشغيل لكن بزرار إغلاق بس، من غير ما يودّي المستخدم لقائمة
    الأوامر الكاملة (اللي مالهاش علاقة برسالة الترحيب اللي هو جاي منها)."""
    answer_callback_no_emoji(call.id, 'تم فتح أوامر الميوزك')
    mk = types.InlineKeyboardMarkup(row_width=1)
    mk.row(dbtn('إغلاق', 'redx', callback_data='menu_close', style='danger'))
    send_rich_text(call.message.chat.id, PLAY_TEXT, reply_markup=mk, parse_mode='MarkdownV2')

@bot.callback_query_handler(func=lambda c: c.data == 'start_protect')
def cb_start_protect(call):
    answer_callback_no_emoji(call.id, 'تم فتح أوامر الحماية')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    mk = types.InlineKeyboardMarkup(row_width=1)
    mk.row(dbtn('إغلاق', 'redx', callback_data='menu_close', style='danger'))
    send_rich_text(call.message.chat.id, PROTECT_TEXT, reply_markup=mk, parse_mode='MarkdownV2')

def start_welcome_html():
    """نص رسالة الترحيب الخاص — من غير أي إيموجي (custom ولا عادية)، بنفس
    شكل الفاصلة النصية المستخدمة في رسالة الترحيب المرجعية."""
    disp_name = BOT_DISPLAY_NAME or 'Bot Music'
    return f'• : اهلا بك في بوت {esc_html(disp_name)}\n\n• : أول بوت يجمع بين الميوزك والحماية\n\n• : يدعم تشغيل الأغاني والفيديو والأفلام في الاتصال\n\n• : ضيفني لمجموعتك وهحميها واشغلك ميوزك\n\n• : سيتم تفعيل البوت وانضمام المساعد\n\n• : استخدم الأزرار لمعرفة أوامر الاستخدام'

def start_rich_buttons_html():
    """أزرار رسالة الترحيب الخاص بستايل tg-button-row / tg-button — نفس ستايل تجربه.py،
    بنفس الأزرار والترتيب الأصلي، وبإيموجي مميزة (custom emoji) حقيقية جوه نص كل زرار.
    كل زرار بإيموجي مختلفة عن الباقي (من الإيموجي اللي اتأكد إنها شغالة فعلاً)،
    وبنفس قيم الـ callback_data عشان الهاندلرز الحالية تفضل شغالة."""
    rows = []
    if BUY_BOT_URL:
        rows.append(f'<tg-button-row>{rich_button_html('💎', url=BUY_BOT_URL, style='success', emoji_html=rce('diamond_ok'))}</tg-button-row>')
    rows.append(f'<tg-button-row>{rich_button_html('🎶', callback_data='start_play', style='success', emoji_html=rce('music_note'))}</tg-button-row>')
    dev_btns = ''
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if DEVELOPER_URL:
        dev_btns += rich_button_html('👤', url=DEVELOPER_URL, style='success', emoji_html=rce('person_ok'))
    if SOURCE_CHANNEL_URL:
        dev_btns += rich_button_html('➡️', url=SOURCE_CHANNEL_URL, style='success', emoji_html=rce('arrow_next'))
    if dev_btns:
        rows.append(f'<tg-button-row>{dev_btns}</tg-button-row>')
    rows.append(f'<tg-button-row>{rich_button_html('✈️', url=f'https://t.me/{BOT_USERNAME}?startgroup=true', style='success', emoji_html=rce('airplane'))}</tg-button-row>')
    return ''.join(rows)

@bot.message_handler(commands=['start'])
def send_welcome(message):
    from new_user_notifications import notify_new_user
    notify_new_user(bot, message, DEVELOPER_IDS)
    if admin_block_check(message):
        return
    if message.chat.type == 'private':
        if force_sub_wall(message):
            return
    disp_name = BOT_DISPLAY_NAME or 'Bot Music'
    welcome_lines = [f'• : اهلا بك في بوت {esc_html(disp_name)}', '• : أول بوت يجمع بين الميوزك والحماية', '• : يدعم تشغيل الأغاني والفيديو والأفلام في الاتصال', '• : ضيفني لمجموعتك وهحميها واشغلك ميوزك', '• : سيتم تفعيل البوت وانضمام المساعد', '• : استخدم الأزرار لمعرفة أوامر الاستخدام']
    txt = '\n\n'.join((f'<blockquote><b>{line}</b></blockquote>' for line in welcome_lines))
    mk = types.InlineKeyboardMarkup(row_width=2)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if BUY_BOT_URL:
        mk.row(gbtn('لتنصيب بوت مماثل', 'diamond_ok', url=BUY_BOT_URL))
    mk.row(gbtn('أوامر ميوزك', 'music_note', callback_data='start_play'))
    mk.row(gbtn('أوامر الحماية', 'shield', callback_data='start_protect'))
    dev_row = []
    if DEVELOPER_URL:
        dev_row.append(gbtn('المطور', 'person_ok', url=DEVELOPER_URL))
    if SOURCE_CHANNEL_URL:
        dev_row.append(gbtn('قناة البوت', 'arrow_next', url=SOURCE_CHANNEL_URL))
    if dev_row:
        mk.row(*dev_row)
    mk.row(gbtn('aDD Me To Your Groups', 'airplane', url=f'https://t.me/{BOT_USERNAME}?startgroup=true'))
    try:
        if WELCOME_IMAGE_URL:
            send_rich_media_photo(message.chat.id, _resolve_photo_source(WELCOME_IMAGE_URL), caption=txt, reply_markup=mk, parse_mode='HTML', reply_to_message_id=message.message_id)
            if message.chat.type == 'private':
                send_main_reply_keyboard(message.chat.id)
            return
    except Exception as e:
        log_err('send_welcome_photo', e)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        send_rich_text(message.chat.id, txt, reply_markup=mk, parse_mode='HTML', reply_to_message_id=message.message_id)
    except Exception as e:
        log_err('send_welcome', e)
        try:
            reply_rich_text(message, txt, reply_markup=mk, parse_mode='HTML')
        except Exception as e2:
            log_err('send_welcome_fallback', e2)
            reply_rich_text(message, txt)
    if message.chat.type == 'private':
        send_main_reply_keyboard(message.chat.id)
WELCOME_REPLY_ACTIONS = {'لتنصيب بوت مماثل': 'install', 'أوامر ميوزك': 'music', 'اوامر ميوزك': 'music', 'أوامر الحماية': 'protection', 'اوامر الحماية': 'protection', 'المطور': 'developer', '/المطور': 'developer', 'developer': 'developer', '/developer': 'developer', 'قناة البوت': 'channel', 'add me to your groups': 'add_group'}

def _welcome_reply_action(text):
    normalized = remove_emojis_text(str(text or ''))
    normalized = normalized.replace('️', '').replace('\u200d', '').strip().casefold()
    return WELCOME_REPLY_ACTIONS.get(normalized)

def send_developer_card(message, channel_post=False):
    """Send the developer profile card in groups, private chats, and channels."""
    dev_id = int(DEVELOPER_IDS[0]) if DEVELOPER_IDS else 0
    username = str(DEVELOPER_USERNAME or 'cv3zw').lstrip('@')
    caption = (
        f'- Dev Name : {DEVELOPER_NAME}\n'
        f'- Dev User : @{username}\n'
        f'- Dev iD : {dev_id}'
    )
    markup = types.InlineKeyboardMarkup(row_width=1)
    markup.add(types.InlineKeyboardButton(text='( Raoi )', url=DEVELOPER_URL or f'https://t.me/{username}'))
    photo = None
    if DEVELOPER_PHOTO_URL:
        try:
            photo = _resolve_photo_source(DEVELOPER_PHOTO_URL)
        except Exception as exc:
            logger.warning('DEVELOPER_CARD | configured photo unavailable: %s', exc)
    if photo is None and dev_id:
        try:
            profile = bot.get_user_profile_photos(dev_id, limit=1)
            if profile and profile.photos and profile.photos[0]:
                photo = profile.photos[0][-1].file_id
        except Exception as exc:
            logger.warning('DEVELOPER_CARD | profile photo lookup failed: %s', exc)
    kwargs = {}
    if getattr(message, 'message_id', None) is not None:
        kwargs['reply_to_message_id'] = message.message_id
    try:
        if photo:
            send_rich_media_photo(message.chat.id, photo, caption=caption, reply_markup=markup, **kwargs)
        else:
            send_rich_text(message.chat.id, caption, reply_markup=markup, **kwargs)
    except Exception as exc:
        log_err('send_developer_card', exc)
        try:
            send_rich_text(message.chat.id, caption, reply_markup=markup, **kwargs)
        except Exception as fallback_exc:
            log_err('send_developer_card_fallback', fallback_exc)

@bot.message_handler(func=lambda m: bool(m.text) and _welcome_reply_action(m.text) is not None, content_types=['text'])
def handle_welcome_reply_button(message):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    action = _welcome_reply_action(message.text)
    if action == 'music':
        mk = types.InlineKeyboardMarkup(row_width=1)
        mk.row(dbtn('إغلاق', 'redx', callback_data='menu_close'))
        send_rich_text(message.chat.id, PLAY_TEXT, reply_markup=mk, parse_mode='MarkdownV2')
        return
    if action == 'protection':
        send_rich_text(message.chat.id, PROTECT_TEXT, reply_markup=protect_menu_markup(), parse_mode='MarkdownV2')
        return
    if action == 'developer':
        send_developer_card(message)
        return
    link_actions = {'install': (BUY_BOT_URL, 'التواصل للتنصيب', 'diamond_ok', 'للتنصيب والتواصل، اضغط الزر أدناه.'), 'developer': (DEVELOPER_URL, 'المطور', 'person_ok', 'رابط المطور:'), 'channel': (SOURCE_CHANNEL_URL, 'قناة البوت', 'arrow_next', 'رابط قناة البوت:'), 'add_group': (f'https://t.me/{BOT_USERNAME or OFFICIAL_BOT_USERNAME}?startgroup=true', 'إضافة البوت إلى مجموعة', 'airplane', 'لإضافة البوت إلى مجموعة، اضغط الزر واختر المجموعة.')}
    url, label, icon_key, reply_text = link_actions[action]
    if not url:
        send_rich_text(message.chat.id, 'الرابط غير متاح حاليًا.')
        return
    mk = types.InlineKeyboardMarkup(row_width=1)
    mk.row(gbtn(label, icon_key, url=url))
    send_rich_text(message.chat.id, reply_text, reply_markup=mk)

@bot.channel_post_handler(func=lambda m: bool(m.text) and m.text.strip().casefold() in ('المطور', '/المطور', 'developer'))
def cmd_developer_channel_post(message):
    send_developer_card(message, channel_post=True)

@bot.message_handler(commands=['المالك', 'مالك', 'owner'])
def cmd_owner(message):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """أمر 'المالك' — بيعرض بطاقة المالك (اسم + يوزر + بايو) مع صورة (لو
    متاحة ومناسبة) وزرار تواصل ملوّن، بستايل تجربه.py."""
    caption = f'{ce('medal')} *بطاقة المالك*\n\n• *الاسم:* {esc('( ' + OWNER_NAME + ' )')}\n• *اليوزر:* {esc('( @' + OWNER_USERNAME + ' )')}\n• *البايو:* {esc(OWNER_BIO)}'
    mk = types.InlineKeyboardMarkup(row_width=1)
    if OWNER_CONTACT_URL:
        mk.row(types.InlineKeyboardButton(text='تواصل مع المالك', url=OWNER_CONTACT_URL, style='success'))
    sent = False
    if OWNER_PHOTO_URL and os.path.exists(OWNER_PHOTO_URL):
        try:
            send_rich_media_photo(message.chat.id, _resolve_photo_source(OWNER_PHOTO_URL), caption=caption, reply_markup=mk, parse_mode='MarkdownV2')
            sent = True
        except Exception as e:
            log_err('cmd_owner_photo', e)
    if not sent:
        try:
            send_rich_text(message.chat.id, caption, reply_markup=mk, parse_mode='MarkdownV2')
        except Exception as e:
            log_err('cmd_owner_text', e)
            reply_rich_text(message, caption)

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('السورس', 'سورس', 'source', 'Source', 'SOURCE'))
def cmd_source(message):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """أمر 'السورس' — يعرض رسالة ترحيبية بستايل مميز مع زرار شراء بوت وزرار المطور (الاتنين أخضر)."""
    txt = f'{ce('music')} *ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ sᴏᴜʀᴄᴇ ᴍᴜsɪᴄ*\n\n{ce('bolt')} *بوت موسيقى قوي وسريع لتشغيل الأغاني والفيديوهات في الاتصال*\n{ce('bulb')} *استخدم الأزرار تحت للتواصل أو تنصيب نسخة زي البوت*\n'
    mk = types.InlineKeyboardMarkup(row_width=1)
    if BUY_BOT_URL:
        mk.row(gbtn('شراء بوت', 'diamond_ok', url=BUY_BOT_URL))
    if DEVELOPER_URL:
        mk.row(gbtn('المطور', 'person_ok', url=DEVELOPER_URL))
    try:
        if WELCOME_IMAGE_URL:
            send_rich_media_photo(message.chat.id, _resolve_photo_source(WELCOME_IMAGE_URL), caption=txt, reply_markup=mk, parse_mode='MarkdownV2', reply_to_message_id=message.message_id)
            return
    except Exception as e:
        log_err('cmd_source_photo', e)
    try:
        reply_rich_text(message, txt, reply_markup=mk, parse_mode='MarkdownV2')
    except Exception as e:
        log_err('cmd_source', e)
        reply_rich_text(message, 'ᴡᴇʟᴄᴏᴍᴇ ᴛᴏ sᴏᴜʀᴄᴇ ᴍᴜsɪᴄ', reply_markup=mk)

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'تعيين صورة البوت')
def cmd_set_bot_photo(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """للمطور فقط — رد على صورة بالأمر ده عشان تتحفظ كصورة رسالة الترحيب في الخاص."""
    if not is_developer(msg.from_user.id):
        reply_rich_text(msg, f'{ce('ban_on')} للمطور فقط\\.', parse_mode='MarkdownV2')
        return
    if not (msg.reply_to_message and msg.reply_to_message.photo):
        reply_rich_text(msg, f'{ce('triangle')} لازم ترد على صورة بالأمر `تعيين صورة البوت`\\.', parse_mode='MarkdownV2')
        return
    global WELCOME_IMAGE_URL
    WELCOME_IMAGE_URL = msg.reply_to_message.photo[-1].file_id

    def _upd(d):
        ident = d.get('bot_identity') or {}
        ident['photo'] = WELCOME_IMAGE_URL
        d['bot_identity'] = ident
    update_admin_data(_upd)
    reply_rich_text(msg, f'{ce('check')} تم تعيين صورة البوت\\.\n{ce('bulb')} هتظهر فوق رسالة الترحيب في الخاص \\(أمر /start\\)\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('تعيين رابط المطور'))
def cmd_set_developer_link(msg):
    """للمطور فقط — بيغيّر رابط زرار 'المطور' في رسالة الترحيب الخاص.
    الصيغة: تعيين رابط المطور @username  أو  تعيين رابط المطور https://t.me/..."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not is_developer(msg.from_user.id):
        reply_rich_text(msg, f'{ce('ban_on')} للمطور فقط\\.', parse_mode='MarkdownV2')
        return
    arg = msg.text.strip()[len('تعيين رابط المطور'):].strip()
    if not arg:
        reply_rich_text(msg, f'{ce('bulb')} *الصيغة:*\n`تعيين رابط المطور @username`\nأو\n`تعيين رابط المطور https://t.me/username`', parse_mode='MarkdownV2')
        return
    global DEVELOPER_URL, DEVELOPER_USERNAME
    if arg.startswith('http://') or arg.startswith('https://'):
        DEVELOPER_URL = _normalize_tg_username_url(arg, DEVELOPER_URL)
        persisted = {'developer_url': DEVELOPER_URL}
    else:
        DEVELOPER_USERNAME = arg.lstrip('@')
        DEVELOPER_URL = _normalize_tg_username_url(DEVELOPER_USERNAME, DEVELOPER_URL)
        persisted = {'developer': DEVELOPER_USERNAME, 'developer_url': DEVELOPER_URL}

    def _upd(d):
        ident = d.get('bot_identity') or {}
        ident.update(persisted)
        d['bot_identity'] = ident
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    update_admin_data(_upd)
    reply_rich_text(msg, f'{ce('check')} تم تعيين رابط زرار المطور\\:\n{esc(DEVELOPER_URL)}', parse_mode='MarkdownV2')

@bot.callback_query_handler(func=lambda c: c.data == 'cmd_list')
def cb_cmd_list(call):
    answer_callback_no_emoji(call.id)
    edit_to_main_menu(call.message.chat.id, call.message.message_id)
COMMANDS_TRIGGERS = {'الاوامر', 'اوامر', 'امر', 'الأوامر'}

@bot.message_handler(func=lambda m: m.text and m.text.strip() in COMMANDS_TRIGGERS)
def show_commands_menu(message):
    if not is_group(message):
        reply_rich_text(message, f'{ce('ban_on')} يعمل داخل المجموعات فقط\\.', parse_mode='MarkdownV2')
        return
    send_main_menu(message.chat.id, reply_to_message_id=message.message_id)

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'إخفاء الكيبورد')
def hide_keyboard_command(message):
    hide_reply_keyboard(message.chat.id)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def main_menu_markup():
    mk = types.InlineKeyboardMarkup(row_width=1)
    mk.row(dbtn('اوامر الادمن', 'cogwheel', callback_data='menu_admin'))
    mk.row(dbtn('أوامر ميوزك', 'music', callback_data='menu_play'))
    mk.row(dbtn('اوامر التفعيل', 'check', callback_data='menu_activate'))
    mk.row(dbtn('اوامر الحمايه', 'shield', callback_data='menu_protect'))
    mk.row(dbtn('اوامر اضافيه', 'sparkles', callback_data='menu_extra'))
    mk.row(dbtn('الالعاب', 'gamepad', callback_data='menu_games'))
    mk.row(dbtn('اغلاق', 'redx', callback_data='menu_close'))
    return mk

def protect_menu_markup():
    """أزرار القائمة الفرعية للحماية"""
    mk = types.InlineKeyboardMarkup(row_width=1)
    mk.row(dbtn('حظر وكتم وطرد', 'ban_on', callback_data='prot_block'))
    mk.row(dbtn('قفل المحتوى', 'lock', callback_data='prot_locks'))
    mk.row(dbtn('الترحيب والوداع', 'party', callback_data='prot_welcome'))
    mk.row(dbtn('الردود التلقائية', 'chat', callback_data='prot_replies'))
    mk.row(dbtn('الرتب المخصصة', 'medal', callback_data='prot_ranks'))
    mk.row(dbtn('رجوع', 'redx', callback_data='menu_main'))
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return mk

def safe_edit(cid, mid, text, reply_markup=None, fallback_call=None):
    """Edit through Rich Messages; if Telegram refuses the edit, send a new Rich message."""
    try:
        result = edit_rich_text(text, cid, mid, reply_markup=reply_markup, parse_mode='MarkdownV2')
        if result is not False:
            return result
    except Exception as e:
        logger.warning('safe_edit Rich edit failed: %s', _redact_sensitive(e))
    try:
        return send_rich_text(cid, text, reply_markup=reply_markup, parse_mode='MarkdownV2')
    except Exception as e:
        logger.warning('safe_edit Rich fallback failed: %s', _redact_sensitive(e))
        return None
ADMIN_ONLY_MENUS = {'menu_admin', 'menu_protect', 'prot_block', 'prot_locks', 'prot_welcome', 'prot_replies', 'prot_ranks', 'prot_banned_list', 'prot_muted_list'}

@bot.callback_query_handler(func=lambda c: c.data.startswith('menu_') or c.data.startswith('prot_'))
def handle_menu(call):
    d = call.data
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    cid = call.message.chat.id
    mid = call.message.message_id
    uid = call.from_user.id
    if d in ADMIN_ONLY_MENUS:
        if d in ('menu_admin', 'menu_protect'):
            ok = is_chat_admin(cid, uid) or is_developer(uid) or _any_rank_perm(cid, uid)
        else:
            ok = has_bot_permission_ids(cid, uid, section=d)
        if not ok:
            answer_callback_no_emoji(call.id, f'🚫 هذا القسم للمشرفين فقط!', show_alert=True)
            return
    answer_callback_no_emoji(call.id)
    if d == 'menu_main':
        edit_to_main_menu(cid, mid)
    elif d == 'menu_close':
        try:
            bot.delete_message(cid, mid)
        except:
            pass
    elif d == 'menu_admin':
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        safe_edit(cid, mid, ADMIN_TEXT, back_btn())
    elif d == 'menu_play':
        safe_edit(cid, mid, PLAY_TEXT, back_btn())
    elif d == 'menu_dev':
        safe_edit(cid, mid, DEV_TEXT, back_btn())
    elif d == 'menu_extra':
        safe_edit(cid, mid, EXTRA_TEXT, back_btn())
    elif d == 'menu_games':
        safe_edit(cid, mid, GAMES_TEXT, back_btn())
    elif d == 'menu_protect':
        safe_edit(cid, mid, PROTECT_TEXT, protect_menu_markup())
    elif d == 'prot_block':
        mkb = types.InlineKeyboardMarkup(row_width=1)
        mkb.row(dbtn('المحظورين', 'ban_on', callback_data='prot_banned_list'))
        mkb.row(dbtn('المكتومين', 'mute_on', callback_data='prot_muted_list'))
        mkb.row(dbtn('رجوع', 'redx', callback_data='menu_protect'))
        safe_edit(cid, mid, BLOCK_TEXT, mkb)
    elif d == 'prot_banned_list':
        dd = load_admin_data()
        recs = [r for r in dd.get('group_bans', []) if r['chat_id'] == cid]
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if not recs:
            txt = f'{ce('ban_on')} *《 المحظورين 》*\n{ce('warn')} لا يوجد محظورين في الجروب ده حاليًا\\.'
            mkb = None
        else:
            lines = [f'{ce('ban_on')} *《 المحظورين 》* — *{len(recs)}*']
            mkb = types.InlineKeyboardMarkup(row_width=1)
            for r in recs:
                lines.append(f'{ce('info_box')} *{esc(r['name'])}* — `{r['user_id']}`')
                mkb.row(types.InlineKeyboardButton(text=f'✅ فك حظر {r['name']}', callback_data=f'unban_{cid}_{r['user_id']}', style='primary', icon_custom_emoji_id=CE['ban_off']))
            txt = '\n'.join(lines)
        if mkb is None:
            mkb = types.InlineKeyboardMarkup()
        mkb.row(dbtn('رجوع', 'redx', callback_data='prot_block'))
        safe_edit(cid, mid, txt, mkb)
    elif d == 'prot_muted_list':
        dd = load_admin_data()
        recs = [r for r in dd.get('muted_log', []) if r['chat_id'] == cid]
        if not recs:
            txt = f'{ce('mute_on')} *《 المكتومين 》*\n{ce('warn')} لا يوجد مكتومين في الجروب ده حاليًا\\.'
            mkb = None
        else:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            lines = [f'{ce('mute_on')} *《 المكتومين 》* — *{len(recs)}*']
            mkb = types.InlineKeyboardMarkup(row_width=1)
            for r in recs:
                lines.append(f'{ce('info_box')} *{esc(r['name'])}* — `{r['user_id']}`')
                mkb.row(types.InlineKeyboardButton(text=f'🔊 فك كتم {r['name']}', callback_data=f'unmute_{cid}_{r['user_id']}', style='primary', icon_custom_emoji_id=CE['mute_off']))
            txt = '\n'.join(lines)
        if mkb is None:
            mkb = types.InlineKeyboardMarkup()
        else:
            mkb.row(dbtn('مسح كل المكتومين', 'trash', callback_data=f'clear_all_muted_{cid}'))
        mkb.row(dbtn('رجوع', 'redx', callback_data='prot_block'))
        safe_edit(cid, mid, txt, mkb)
    elif d == 'prot_locks':
        safe_edit(cid, mid, LOCKS_TEXT, back_btn('menu_protect'))
    elif d == 'prot_welcome':
        safe_edit(cid, mid, WELCOME_TEXT, back_btn('menu_protect'))
    elif d == 'prot_replies':
        safe_edit(cid, mid, REPLIES_TEXT, back_btn('menu_protect'))
    elif d == 'prot_ranks':
        safe_edit(cid, mid, RANKS_TEXT, back_btn('menu_protect'))

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.callback_query_handler(func=lambda c: c.data.startswith('clear_all_muted_'))
def cb_clear_all_muted(call):
    log_cb(call, '[clear_all_muted]')
    chat_id = int(call.data[len('clear_all_muted_'):])
    if not is_chat_admin(chat_id, call.from_user.id):
        answer_callback_no_emoji(call.id, '🚫 للمشرفين فقط!', show_alert=True)
        return
    done, failed = _clear_all_muted(chat_id)
    answer_callback_no_emoji(call.id, f'✅ تم فك الكتم عن {done} عضو', show_alert=True)
    txt = f'{ce('trash')} *تم فك الكتم عن {done} عضو بواسطة* *{esc(call.from_user.first_name)}*\\.'
    if failed:
        txt += f'\n{ce('triangle')} *تعذّر مع:* {esc(', '.join(failed))}'
    mk = types.InlineKeyboardMarkup()
    mk.row(dbtn('رجوع', 'redx', callback_data='prot_block'))
    safe_edit(chat_id, call.message.message_id, txt, mk)
SAVEFROM_BASE = 'https://www-savefrom.com'
SAVEFROM_SECRET = os.environ.get('SAVEFROM_SECRET', '').strip()
SAVEFROM_TS_CONST = 1788369310133
SAVEFROM_MAX_BYTES = 1024 * 1024 * 1024

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _is_video_url(value):
    return bool(re.match('^https?://(?:www\\.)?(?:youtube\\.com/(?:watch\\?[^\\s]+|shorts/[^\\s]+|live/[^\\s]+)|youtu\\.be/[^\\s]+)', (value or '').strip(), re.I))

def _extract_video_id(video_url):
    """يستخرج آيدي فيديو يوتيوب من رابط (watch/shorts/live/youtu.be)."""
    m = re.search('(?:v=|shorts/|live/|youtu\\.be/)([A-Za-z0-9_-]{6,})', video_url or '')
    return m.group(1) if m else None

def _youtube_thumbnail_url(video_id_or_url):
    """يبني رابط صورة غلاف الفيديو (thumbnail) الحقيقية مباشرة من آيدي الفيديو
    أو من رابط يوتيوب كامل — بيُستخدم عشان كارت 'جاري التشغيل' يعرض صورة
    الأغنية الفعلية بدل خلفية فاضية."""
    vid = video_id_or_url
    if vid and ('youtube.com' in vid or 'youtu.be' in vid):
        vid = _extract_video_id(vid)
    if not vid:
        return None
    return f'https://i.ytimg.com/vi/{vid}/hqdefault.jpg'

def _parse_duration_text(text):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """يحوّل نص مدة زي '3:45' أو '1:02:10' لعدد ثواني صحيح."""
    try:
        parts = [int(x) for x in str(text).strip().split(':')]
        return sum((v * 60 ** i for i, v in enumerate(reversed(parts))))
    except Exception:
        return 0
_YT_META_CACHE = {}
_SEARCH_CACHE = {}

def _youtube_search_multi(query, limit=5):
    """يبحث في يوتيوب باسم الأغنية ويرجّع [(title, video_id), ...] لأول limit نتيجة.
    النتائج متخزنة مؤقتًا 10 دقايق — البحث المتكرر بيستجيب فورًا من الكاش."""
    cache_key = (query.strip().lower(), limit)
    cached = _SEARCH_CACHE.get(cache_key)
    if cached and time.time() - cached[1] < 600:
        return cached[0]
    html = requests.get('https://www.youtube.com/results', params={'search_query': query}, headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36', 'Accept-Language': 'en-US,en;q=0.9'}, timeout=15).text
    m = re.search('var ytInitialData = ({.*?});</script>', html)
    if not m:
        raise RuntimeError('تعذر قراءة نتائج يوتيوب')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    data = json.loads(m.group(1))
    items = data['contents']['twoColumnSearchResultsRenderer']['primaryContents']['sectionListRenderer']['contents'][0]['itemSectionRenderer']['contents']
    results = []
    for item in items:
        if 'videoRenderer' in item:
            v = item['videoRenderer']
            title = v['title']['runs'][0]['text']
            vid = v['videoId']
            results.append((title, vid))
            dur_text = (v.get('lengthText') or {}).get('simpleText')
            view_text = (v.get('viewCountText') or {}).get('simpleText', '')
            views_num = 0
            vm = re.search('([\\d.,]+)\\s*([KMB]?)', view_text.replace(',', ''), re.I) if view_text else None
            if vm:
                mult = {'K': 1000, 'M': 1000000, 'B': 1000000000}.get(vm.group(2).upper(), 1)
                try:
                    views_num = int(float(vm.group(1)) * mult)
                except ValueError:
                    views_num = 0
            _YT_META_CACHE[vid] = {'title': title, 'duration': _parse_duration_text(dur_text) if dur_text else 0, 'views': views_num}
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if len(results) >= limit:
            break
    _SEARCH_CACHE[cache_key] = (results, time.time())
    return results

def _youtube_search_first(query):
    """يبحث في يوتيوب باسم الأغنية ويرجّع (title, url) لأول نتيجة، عشان نمرر
    الرابط بعدين لـ SaveFrom بنفس طريقة التحميل العادية."""
    results = _youtube_search_multi(query, limit=1)
    if not results:
        raise RuntimeError('لا توجد نتائج بحث عن الأغنية دي')
    title, vid = results[0]
    return (title, f'https://www.youtube.com/watch?v={vid}')
_MOVIE_CACHE = {}

def _archive_movie_search(query, limit=5):
    """يبحث عن أفلام متاحة قانونيًا في Internet Archive ويرجع روابط ملفات مباشرة."""
    q = (query or '').strip()
    if not q:
        return []
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    params = {'q': f'mediatype:movies AND title:("{q}")', 'fl[]': ['identifier', 'title', 'year'], 'rows': max(1, min(int(limit), 10)), 'page': 1, 'output': 'json'}
    r = requests.get('https://archive.org/advancedsearch.php', params=params, headers={'User-Agent': 'MusicBot/1.0'}, timeout=20)
    r.raise_for_status()
    docs = (r.json().get('response') or {}).get('docs') or []
    results = []
    for doc in docs:
        ident = doc.get('identifier')
        if not ident:
            continue
        try:
            meta = requests.get(f'https://archive.org/metadata/{ident}', headers={'User-Agent': 'MusicBot/1.0'}, timeout=20).json()
            files = meta.get('files') or []
        except Exception as exc:
            logger.warning('Internet Archive metadata failed for %s: %s', ident, exc)
            continue
        candidates = []
        for f in files:
            name = str(f.get('name') or '')
            if not name.lower().endswith(('.mp4', '.webm', '.mkv', '.ogv')):
                continue
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            if name.lower().endswith(('_thumb.mp4', '.gif.mp4')):
                continue
            try:
                size = int(float(f.get('size') or 0))
            except Exception:
                size = 0
            if size and size > 2 * 1024 * 1024 * 1024:
                continue
            rank = 0 if name.lower().endswith('.mp4') else 1
            candidates.append((rank, size, name))
        if not candidates:
            continue
        _, size, filename = sorted(candidates, key=lambda x: (x[0], x[1] or 10 ** 30))[0]
        title = str(doc.get('title') or meta.get('metadata', {}).get('title') or ident)
        year = doc.get('year') or meta.get('metadata', {}).get('year') or ''
        label = f'{title} ({year})' if year else title
        results.append({'title': label, 'url': f'https://archive.org/download/{urllib.parse.quote(ident)}/{urllib.parse.quote(filename)}', 'identifier': ident, 'size': size, 'thumbnail': f'https://archive.org/services/img/{urllib.parse.quote(ident)}'})
    return results

def _download_direct_video(url, title_hint='فيلم'):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """ينزل ملف فيديو مباشر من مصدر قانوني مع حد حجم واسم آمن."""
    os.makedirs('downloads', exist_ok=True)
    ext = os.path.splitext(urllib.parse.urlparse(url).path)[1].lower()
    if ext not in ('.mp4', '.webm', '.mkv', '.ogv'):
        ext = '.mp4'
    out = os.path.join('downloads', 'movie_' + hashlib.sha256(url.encode()).hexdigest()[:16] + ext)
    with requests.get(url, stream=True, allow_redirects=True, headers={'User-Agent': 'MusicBot/1.0'}, timeout=(20, 120)) as r:
        r.raise_for_status()
        try:
            total = int(r.headers.get('Content-Length') or 0)
        except Exception:
            total = 0
        if total > 2 * 1024 * 1024 * 1024:
            raise RuntimeError('حجم الفيلم أكبر من 2 جيجابايت')
        got = 0
        with open(out, 'wb') as f:
            for chunk in r.iter_content(chunk_size=1024 * 1024):
                if not chunk:
                    continue
                got += len(chunk)
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                if got > 2 * 1024 * 1024 * 1024:
                    raise RuntimeError('حجم الفيلم أكبر من 2 جيجابايت')
                f.write(chunk)
    if not os.path.isfile(out) or os.path.getsize(out) < 100 * 1024:
        raise RuntimeError('ملف الفيلم فارغ أو غير صالح')
    duration = 0
    try:
        probe = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'default=noprint_wrappers=1:nokey=1', out], capture_output=True, text=True, timeout=30, check=False)
        duration = int(float((probe.stdout or '0').strip() or 0))
    except Exception:
        pass
    return (out, title_hint, duration)

def _savefrom_signed_payload(url, session):
    offset = 0
    try:
        msec = session.get(f'{SAVEFROM_BASE}/msec', timeout=10).json().get('msec')
        if msec is not None:
            offset = int(time.time() * 1000) - int(float(msec) * 1000)
            if abs(offset) < 60000:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                offset = 0
    except Exception as exc:
        logger.debug('SaveFrom msec unavailable: %s', exc)
    timestamp = int(time.time() * 1000) - offset
    signature = hashlib.sha256(f'{url}{timestamp}{SAVEFROM_SECRET}'.encode('utf-8')).hexdigest()
    return {'sf_url': url, 'ts': timestamp, '_ts': SAVEFROM_TS_CONST, '_tsc': offset, '_s': signature}

def _download_stream(session, url, path, referer=None):
    headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36', 'Accept': '*/*', 'X-Requested-With': 'XMLHttpRequest'}
    if referer:
        headers['Referer'] = referer
    with session.get(url, headers=headers, stream=True, timeout=(15, 35), allow_redirects=True) as response:
        response.raise_for_status()
        total = 0
        with open(path, 'wb') as output:
            for chunk in response.iter_content(1024 * 1024):
                if not chunk:
                    continue
                total += len(chunk)
                if total > SAVEFROM_MAX_BYTES:
                    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                    raise RuntimeError('حجم الملف أكبر من الحد المسموح')
                output.write(chunk)
    if total == 0:
        raise RuntimeError('الموقع أعاد ملفًا فارغًا')
    return total

def savefrom_download(video_url, media_type='mp3', quality=720):
    if not _is_video_url(video_url):
        raise ValueError('أرسل رابط YouTube مباشر يبدأ بـ https://')
    session = requests.Session()
    session.headers.update({'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36', 'Referer': f'{SAVEFROM_BASE}/en5/youtube-music-downloader', 'X-Requested-With': 'XMLHttpRequest'})
    payload = _savefrom_signed_payload(video_url, session)
    if media_type == 'mp3':
        payload['converter'] = 'ffmpeg-mp3'
    result = None
    last_convert_err = None
    for attempt in range(1, 4):
        try:
            response = session.post(f'{SAVEFROM_BASE}/api/convert', data=payload, timeout=60)
            response.raise_for_status()
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            result = response.json()
            if isinstance(result, dict) and result.get('meta'):
                break
            last_convert_err = RuntimeError(result.get('message') if isinstance(result, dict) else f'استجابة غير مفهومة من SaveFrom: {response.text[:200]}')
        except Exception as exc:
            last_convert_err = exc
        logger.warning('SaveFrom convert attempt %d/3 failed: %s', attempt, last_convert_err)
        time.sleep(1.5 * attempt)
    if not (isinstance(result, dict) and result.get('meta')):
        raise RuntimeError(f'SaveFrom فشل في تحويل الرابط: {last_convert_err}')
    title = re.sub('[\\\\/:*?\\"<>|]+', '_', result.get('meta', {}).get('title') or 'ملف YouTube').strip()[:120]
    os.makedirs('downloads', exist_ok=True)
    video_id = re.sub('[^A-Za-z0-9_-]', '', str(result.get('id') or int(time.time())))
    ext = 'mp3' if media_type == 'mp3' else 'mp4'
    final_path = os.path.join('downloads', f'{video_id}.{ext}')
    candidates = []
    if media_type == 'mp4':
        all_mp4 = [x for x in result.get('url') or [] if str(x.get('type', '')).startswith('mp4') and x.get('url')]
        direct_mp4 = [x for x in all_mp4 if x.get('downloadable')]
        converter_mp4 = [x for x in all_mp4 if x.get('isConverterUI')]
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        candidates = direct_mp4 + converter_mp4
        candidates.sort(key=lambda x: (not bool(x.get('downloadable')), -int(x.get('quality') or 0)))
        candidates = [x for x in candidates if int(x.get('quality') or 0) <= quality] or candidates
    else:
        converter = [x for x in result.get('url') or [] if x.get('url') and x.get('isConverterUI')]
        converter.sort(key=lambda x: int(x.get('quality') or 0))
        candidates.extend(converter)
        bundled = [x for x in result.get('url') or [] if x.get('url') and x.get('audioCodec') and (not x.get('no_audio'))]
        bundled.sort(key=lambda x: int(x.get('quality') or 0), reverse=True)
        candidates.extend(bundled)
        direct_audio = [x for x in result.get('url') or [] if x.get('url') and x.get('audio')]
        direct_audio.sort(key=lambda x: int(x.get('quality') or 0), reverse=True)
        candidates.extend(direct_audio)
        for q in ('192', '256', '320'):
            item = (result.get('stream', {}).get('mp3', {}) or {}).get(q)
            for stream_url in (item or {}).get('streams', []):
                candidates.append({'url': urllib.parse.urljoin(SAVEFROM_BASE, stream_url), 'ext': 'mp3', 'converter': True})
    if not candidates:
        raise RuntimeError('SaveFrom لم يعرض رابط تنزيل مناسب')
    last_error = None
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    for candidate in candidates[:6]:
        temp = final_path + '.part'
        try:
            _download_stream(session, candidate['url'], temp, session.headers['Referer'])
            candidate_ext = candidate.get('ext', ext).lower()
            if media_type == 'mp3' and candidate_ext != 'mp3':
                converted = final_path + '.converted.mp3'
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', temp, '-vn', '-codec:a', 'libmp3lame', '-b:a', '192k', converted], check=True, timeout=180)
                os.replace(converted, final_path)
                os.remove(temp)
            else:
                os.replace(temp, final_path)
            duration_text = str(result.get('meta', {}).get('duration') or '0')
            try:
                duration_parts = [int(x) for x in duration_text.split(':')]
                duration_seconds = sum((value * 60 ** index for index, value in enumerate(reversed(duration_parts))))
            except (TypeError, ValueError):
                duration_seconds = 0
            return (final_path, title, duration_seconds)
        except Exception as exc:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            last_error = exc
            try:
                if os.path.exists(temp):
                    os.remove(temp)
            except OSError:
                pass
            logger.warning('SaveFrom candidate failed: %s', exc)
    raise RuntimeError(f'تعذر تنزيل الملف من SaveFrom: {last_error}')
YTDLP_COOKIES_FILE = os.environ.get('YTDLP_COOKIES', YOUTUBE_COOKIES_FILE)
YTDLP_BROWSER = os.environ.get('YTDLP_BROWSER', '').strip().lower()
_COOKIES_HELP = 'يوتيوب رفض التحميل من السيرفر (حماية ضد الروبوتات). الحل: ضع ملف youtube_cookies.txt (من متصفح مسجّل دخول يوتيوب عبر إضافة Get cookies.txt LOCALLY) جنب ملف البوت، أو حدّث yt-dlp. وبعدها أعد المحاولة.'
_YTDLP_SEM = threading.BoundedSemaphore(3)

def _ytdlp_cmd():
    return [sys.executable, '-m', 'yt_dlp']
_YTDLP_UPDATED_ONCE = False

def _ytdlp_self_update():
    """لا يُثبّت أو يحدّث أي اعتماد أثناء التشغيل."""
    logger.info('yt-dlp updates are operator-managed; install with requirements.txt')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return False
_DOWNLOAD_CACHE = {}
_ACTIVE_DOWNLOADS = {}
_ACTIVE_DOWNLOADS_LOCK = threading.Lock()

def _av_streams(path):
    """يرجّع (فيه_فيديو، فيه_صوت) — لو ffprobe مش موجود يرجّع (True, True)."""
    if not shutil.which('ffprobe'):
        return (True, True)
    try:
        proc = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', str(path)], capture_output=True, text=True, timeout=30)
        kinds = [s.strip() for s in (proc.stdout or '').replace('\n', ',').split(',')]
        return ('video' in kinds, 'audio' in kinds)
    except Exception:
        return (True, True)

def _video_meta(path):
    """يرجّع (duration, width, height) بالاستعانة بـ ffprobe.
    لازم نبعتهم مع send_video وإلا تيليجرام بيعرض الفيديو كـ 0:00
    وسهم تحميل بس من غير مشغّل داخلي (المشكلة اللي بتظهر للمستخدم)."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    duration, width, height = (0, None, None)
    if not shutil.which('ffprobe'):
        return (duration, width, height)
    try:
        proc = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height:format=duration', '-of', 'json', str(path)], capture_output=True, text=True, timeout=30)
        info = json.loads(proc.stdout or '{}')
        streams = info.get('streams') or []
        if streams:
            width = int(streams[0].get('width') or 0) or None
            height = int(streams[0].get('height') or 0) or None
        fmt_dur = (info.get('format') or {}).get('duration')
        if fmt_dur:
            duration = int(float(fmt_dur))
    except Exception:
        pass
    return (duration, width, height)

def _ensure_av_streams(path, media_type):
    """يضمن إن MP4 فيه فيديو + صوت معًا (ده اللي يمنع «فيديو صامت» في الاتصال)
    وإن MP3 فيه صوت. لو الحاوية تالفة بيعيد تغليفها بـ ffmpeg -c copy،
    ولو لسه ناقص يرجّع False عشان download_media يجرّب المصدر اللي بعده."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    has_v, has_a = _av_streams(path)
    if media_type == 'mp3':
        if has_a:
            return True
    elif has_v and has_a:
        return True
    if not shutil.which('ffmpeg'):
        return has_a if media_type == 'mp3' else has_v and has_a
    fixed = str(path) + '.remux' + os.path.splitext(str(path))[1]
    try:
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', str(path), '-c', 'copy', fixed], capture_output=True, timeout=600)
        if os.path.exists(fixed) and os.path.getsize(fixed) > 0:
            has_v2, has_a2 = _av_streams(fixed)
            ok = has_a2 if media_type == 'mp3' else has_v2 and has_a2
            if ok:
                os.replace(fixed, str(path))
                logger.info('yt-dlp | ✅ تم إصلاح الحاوية بإعادة التغليف (ffmpeg -c copy)')
                return True
        if os.path.exists(fixed):
            os.remove(fixed)
    except Exception:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            if os.path.exists(fixed):
                os.remove(fixed)
        except OSError:
            pass
    return False

def _cookie_file_valid(path):
    """يتأكد إن ملف الكوكيز فيه سطور كوكيز فعلية (صيغة Netscape) — ملف فاضي يُتجاهل."""
    try:
        with open(path, 'r', encoding='utf-8', errors='ignore') as fh:
            for line in fh:
                s = line.strip()
                if s and (not s.startswith('#')):
                    return True
    except OSError:
        pass
    return False

def _ytdlp_cookies_args():
    # YouTube uses its own cookie file; TikTok continues using cookies.txt.
    if YTDLP_BROWSER:
        return ['--cookies-from-browser', YTDLP_BROWSER]
    _cookies_file = YTDLP_COOKIES_FILE or YOUTUBE_COOKIES_FILE
    if _cookies_file and os.path.exists(_cookies_file) and _cookie_file_valid(_cookies_file):
        return ['--cookies', _cookies_file]
    return []
_JS_RUNTIME_ARGS = None

def _ytdlp_js_args():
    """تفعيل Deno وNode باستخدام المسارات الكاملة."""
    global _JS_RUNTIME_ARGS
    if _JS_RUNTIME_ARGS is None:
        _JS_RUNTIME_ARGS = []
        try:
            probe = subprocess.run(
                _ytdlp_cmd() + ['--help'],
                capture_output=True, text=True, timeout=60
            )
            help_text = (probe.stdout or '') + (probe.stderr or '')
            if 'js-runtimes' in help_text:
                runtime_paths = (
                    ('deno', '/root/.deno/bin/deno'),
                    ('node', '/root/.nvm/versions/node/v20.20.2/bin/node'),
                    ('node', '/usr/bin/node'),
                )
                added = set()
                for runtime, runtime_path in runtime_paths:
                    if runtime in added:
                        continue
                    if os.path.isfile(runtime_path) and os.access(runtime_path, os.X_OK):
                        _JS_RUNTIME_ARGS += [
                            '--js-runtimes', f'{runtime}:{runtime_path}'
                        ]
                        added.add(runtime)
                        logger.info(
                            'yt-dlp | JS runtime متاح: %s (%s)',
                            runtime, runtime_path
                        )
        except Exception as exc:
            logger.warning('yt-dlp | تعذر فحص JS runtimes: %s', exc)
    return _JS_RUNTIME_ARGS

def _ytdlp_extractor_args():
    args = ['--extractor-args', 'youtube:player_client=tv,mweb,web_safari,android,web_embedded']
    po_token = os.environ.get('YTDLP_PO_TOKEN', '').strip()
    if po_token:
        args += ['--extractor-args', f'youtube:po_token={po_token}']
    args += _ytdlp_js_args()
    return args

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _has_video_stream(path):
    """يفحص بـ ffprobe إن الملف فيه مسار فيديو فعلي —
    ده الفرق بين «الفيديو يظهر في الاتصال» و«صوت بس».
    لو ffprobe مش موجود نرجّع True عشان ممنع نوقف تحميل شغال."""
    if not shutil.which('ffprobe'):
        return True
    try:
        proc = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=codec_type', '-of', 'csv=p=0', str(path)], capture_output=True, text=True, timeout=30)
        return proc.returncode == 0 and 'video' in (proc.stdout or '')
    except Exception:
        return True

def _is_valid_media_file(path, media_type):
    """يفحص أول بايتات الملف: يتأكد إنه صوت/فيديو حقيقي مش صفحة HTML فاضية."""
    try:
        if os.path.getsize(path) < 1024:
            return False
        with open(path, 'rb') as fh:
            head = fh.read(16)
    except OSError:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return False
    if head[:5] == b'<!doc' or head[:5] == b'<?xml' or head[:2] == b'<h':
        return False
    if media_type == 'mp3':
        return head[:3] == b'ID3' or (head and head[0] == 255) or head[4:8] == b'ftyp'
    return head[4:8] == b'ftyp' or head[:4] == b'\x1aE\xdf\xa3' or head[:3] == b'\x1aE\xdf'

def _ytdlp_probe(video_url):
    """يرجّع (title, duration_seconds) من بيانات الفيديو قبل التحميل.
    الفحص مش حرج: لو فشل (حماية يوتيوب مثلًا) نرجّع قيم افتراضية
    عشان محاولة التحميل نفسها تتنفذ بدل ما نقفل كل المصادر من أول خطوة."""
    cookies_args = _ytdlp_cookies_args()
    cmd = _ytdlp_cmd() + ['--skip-download', '--dump-json', '--no-warnings', '--no-playlist'] + cookies_args + _ytdlp_extractor_args() + [video_url]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        if proc.returncode != 0 or not proc.stdout.strip():
            err = (proc.stderr or '').strip()
            if cookies_args and ('not a bot' in err or 'Sign in' in err):
                logger.warning('yt-dlp | الكوكيز مرفوضة في فحص الفيديو — إعادة المحاولة بدون كوكيز')
                cmd = _ytdlp_cmd() + ['--skip-download', '--dump-json', '--no-warnings', '--no-playlist'] + _ytdlp_extractor_args() + [video_url]
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
                if proc.returncode == 0 and proc.stdout.strip():
                    info = json.loads(proc.stdout.strip().splitlines()[-1])
                    return (info.get('title') or 'ملف يوتيوب', int(info.get('duration') or 0))
            logger.warning('yt-dlp | تعذر فحص بيانات الفيديو (هيتم التحميل برضه): %s', err[:150])
            return ('ملف يوتيوب', 0)
        info = json.loads(proc.stdout.strip().splitlines()[-1])
        return (info.get('title') or 'ملف يوتيوب', int(info.get('duration') or 0))
    except Exception as exc:
        logger.warning('yt-dlp | فحص بيانات الفيديو فشل (هيتم التحميل برضه): %s', exc)
        return ('ملف يوتيوب', 0)

def ytdlp_download(video_url, media_type='mp3', quality=720, known_meta=None, debug_cb=None, **_kw):
    """يحمّل عبر yt-dlp بكوكيز المتصفح ويرجّع (path, title, duration_seconds).
    known_meta: (title, duration) لو متوفرة أصلًا من نتيجة البحث (_YT_META_CACHE) —
    بيلغي استدعاء _ytdlp_probe المنفصل. debug_cb (اختياري): بيستدعى بنص
    لكل محاولة تحميل (وقتها ونتيجتها) عشان تبان في رسالة الإشعار."""
    if not shutil.which('yt-dlp'):
        try:
            import importlib.util
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            if importlib.util.find_spec('yt_dlp') is None:
                time.sleep(4)
                importlib.invalidate_caches()
                if importlib.util.find_spec('yt_dlp') is None:
                    raise RuntimeError('yt-dlp غير مثبت — تم تجاوز المصدر فورًا')
        except ImportError:
            raise RuntimeError('yt-dlp غير مثبت — تم تجاوز المصدر فورًا')
    if not _is_video_url(video_url):
        raise ValueError('أرسل رابط YouTube مباشر يبدأ بـ https://')
    if known_meta and known_meta[0]:
        title, duration = (known_meta[0], int(known_meta[1] or 0))
    else:
        title, duration = _ytdlp_probe(video_url)
    os.makedirs('downloads', exist_ok=True)
    vid_m = re.search('(?:v=|shorts/|live/|youtu\\.be/)([A-Za-z0-9_-]{6,})', video_url)
    vid = vid_m.group(1) if vid_m else 'video'
    out_tmpl = os.path.join('downloads', '%(id)s.%(ext)s')
    if media_type == 'mp3':
        if shutil.which('ffmpeg'):
            fmt = 'bestaudio[ext=m4a]/bestaudio/best'
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            post = ['-x', '--audio-format', 'm4a']
        else:
            fmt = 'bestaudio[ext=m4a]/bestaudio[acodec^=mp4a]/bestaudio'
            post = []
        ext = 'm4a'
    else:
        fmt = 'bestvideo+bestaudio/best'
        post = ['--merge-output-format', 'mp4']
        ext = 'mp4'
    base_core = _ytdlp_cmd() + ['-f', fmt, '-o', out_tmpl, '--no-playlist', '--no-warnings', '--no-progress', '--socket-timeout', '15', '--retries', '2', '--fragment-retries', '2', '--concurrent-fragments', '8'] + post
    if shutil.which('aria2c'):
        base_core += ['--downloader', 'aria2c', '--downloader-args', 'aria2c:-x 16 -s 16 -k 1M']
    clients_args = _ytdlp_extractor_args()
    cookies_args = _ytdlp_cookies_args()

    def _run_download(cmd, attempts=3):
        return _run_download_inner(cmd, attempts)

    def _run_download_inner(cmd, attempts=3):
        proc = None
        for attempt in range(attempts):
            _t0 = time.time()
            with _YTDLP_SEM:
                _t0 = time.time()
                proc = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
            _t_elapsed = time.time() - _t0
            if proc.returncode != 0:
                _err_tail = ' | '.join((proc.stderr or '').strip().splitlines()[-3:])[:400]
                logger.warning('yt-dlp | ❌ سبب الفشل الفعلي: %s', _err_tail or '(stderr فاضي)')
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            _ok = proc.returncode == 0
            logger.info('yt-dlp | ⏱️ محاولة %d: %.1f ثانية (نتيجة: %s)', attempt + 1, _t_elapsed, 'نجحت' if _ok else 'فشلت')
            if debug_cb:
                try:
                    debug_cb(f'محاولة{attempt + 1}:{_t_elapsed:.1f}ث{('✅' if _ok else '❌')}')
                except Exception:
                    pass
            if proc.returncode == 0:
                break
            logger.warning('yt-dlp | المحاولة %d فشلت — إعادة المحاولة بعد %d ثوانٍ', attempt + 1, 5 * (attempt + 1))
            if 'not a bot' in (proc.stderr or '') or 'Sign in' in (proc.stderr or ''):
                break
            if attempt < attempts - 1:
                time.sleep(1)
        return proc
    # إعطاء الأولوية للكوكيز الصالحة في جميع المحاولات
    variant_cmds = [
        base_core + clients_args + cookies_args + [video_url],
        base_core + cookies_args + [video_url],
    ]
    # المحاولة بدون كوكيز تكون أخيرة فقط عند الحاجة
    variant_cmds.extend([
        base_core + clients_args + [video_url],
        base_core + [video_url],
    ])
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    _dedup = []
    for _c in variant_cmds:
        if _c not in _dedup:
            _dedup.append(_c)
    variant_cmds = _dedup

    def _bot_blocked_early(p):
        return 'not a bot' in (p.stderr or '') or 'Sign in' in (p.stderr or '')
    proc = _run_download(variant_cmds[0], attempts=1)
    for _alt_cmd in variant_cmds[1:]:
        if proc.returncode == 0:
            break
        if not cookies_args and _bot_blocked_early(proc):
            break
        logger.warning('yt-dlp | فشلت المحاولة — تجربة إعدادات بديلة بدون عملاء مفروضين')
        proc = _run_download(_alt_cmd, attempts=1)

    def _bot_blocked(p):
        return 'not a bot' in (p.stderr or '') or 'Sign in' in (p.stderr or '')
    if proc.returncode != 0 and _bot_blocked(proc) and _ytdlp_self_update():
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        for _alt_cmd in variant_cmds[:2]:
            proc = _run_download(_alt_cmd, attempts=1)
            if proc.returncode == 0:
                break
    # Fallback مرن للصوت: تجربة صيغ متعددة بدل الاعتماد على format 18
    if media_type == 'mp3' and (
        proc.returncode != 0 or
        not os.path.exists(os.path.join('downloads', f'{vid}.{ext}'))
    ):
        logger.warning('yt-dlp | بدء fallback مرن للصوت')

        fallback_formats = [
            'bestaudio[ext=m4a]/bestaudio/best',
            'bestaudio',
            'best'
        ]

        _fallback_done = False
        for _fmt in fallback_formats:
            fallback_core = _ytdlp_cmd() + [
                '-f', _fmt,
                '-o', out_tmpl,
                '--no-playlist',
                '--no-warnings',
                '--no-progress',
                '--socket-timeout', '20',
                '--retries', '2',
                '--fragment-retries', '2',
                '--concurrent-fragments', '4'
            ]

            if shutil.which('ffmpeg'):
                fallback_core += ['-x', '--audio-format', 'm4a']

            fallback_variants = [
                fallback_core + clients_args + cookies_args + [video_url],
                fallback_core + clients_args + [video_url],
                fallback_core + cookies_args + [video_url],
                fallback_core + [video_url]
            ]

            _fallback_seen = set()
            for _fallback_cmd in fallback_variants:
                _fallback_key = tuple(_fallback_cmd)
                if _fallback_key in _fallback_seen:
                    continue
                _fallback_seen.add(_fallback_key)

                proc = _run_download(_fallback_cmd, attempts=1)
                _expected = os.path.join('downloads', f'{vid}.m4a')
                if proc.returncode == 0 and os.path.exists(_expected):
                    ext = 'm4a'
                    _fallback_done = True
                    logger.info('yt-dlp | نجح fallback الصوت بصيغة M4A (%s)', _fmt)
                    break

                logger.warning(
                    'yt-dlp | فشل fallback (%s): %s',
                    _fmt, (proc.stderr or '').strip()[-250:]
                )

            if _fallback_done:
                break

    path = os.path.join('downloads', f'{vid}.{ext}')
    if proc.returncode == 0 and (not os.path.exists(path)):
        import glob as _glob
        _cands = [c for c in _glob.glob(os.path.join('downloads', f'{vid}.*')) if not c.endswith(('.part', '.ytdl', '.temp', '.json'))]
        if _cands:
            path = max(_cands, key=os.path.getmtime)
            ext = os.path.splitext(path)[1].lstrip('.')
    if proc.returncode != 0 or not os.path.exists(path):
        err = (proc.stderr or '').strip() or 'الملف الناتج غير موجود (stdout: %s)' % (proc.stdout or '').strip()[-150:]
        if 'not a bot' in err or 'Sign in' in err:
            raise RuntimeError(_COOKIES_HELP)
        raise RuntimeError(f'فشل تحميل yt-dlp: {err[:200]}')
    if not _is_valid_media_file(path, media_type):
        try:
            os.remove(path)
        except OSError:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            pass
        raise RuntimeError('الملف الناتج تالف \\(مش صوت/فيديو صالح\\) — جرّب تاني')
    if not _ensure_av_streams(path, media_type):
        if media_type == 'mp4':
            logger.warning('yt-dlp | الملف ناقص (صوت/فيديو) — محاولة أخيرة بصيغة الدمج المضمونة')
            subprocess.run(base_core + cookies_args + ['-f', f'best[height<={quality}]/best', video_url], capture_output=True, text=True, timeout=600)
        if not _ensure_av_streams(path, media_type):
            try:
                os.remove(path)
            except OSError:
                pass
            raise RuntimeError('الملف الناتج ناقص (فيديو/صوت) — جاري تجربة مصدر تاني')
    safe_title = re.sub('[\\\\/:*?"<>|]+', '_', title).strip()[:120]
    try:
        _DOWNLOAD_CACHE[video_url, media_type] = (path, safe_title, duration)
        if len(_DOWNLOAD_CACHE) > 50:
            _DOWNLOAD_CACHE.pop(next(iter(_DOWNLOAD_CACHE)))
    except Exception:
        pass
    return (path, safe_title, duration)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _plain_download(session, url, path, referer=None, max_bytes=SAVEFROM_MAX_BYTES):
    """تنزيل مباشر (streaming) مع فحص نوع المحتوى والحجم — يستخدمه مصدر Invidious."""
    headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/126 Safari/537.36', 'Accept': '*/*'}
    if referer:
        headers['Referer'] = referer
    total = 0
    with session.get(url, headers=headers, stream=True, timeout=(15, 90), allow_redirects=True) as response:
        response.raise_for_status()
        ctype = (response.headers.get('Content-Type') or '').lower()
        if 'text/html' in ctype:
            raise RuntimeError('المصدر أعاد صفحة HTML بدل الملف')
        with open(path, 'wb') as output:
            for chunk in response.iter_content(1024 * 1024):
                if not chunk:
                    continue
                total += len(chunk)
                if total > max_bytes:
                    raise RuntimeError('حجم الملف أكبر من الحد المسموح')
                output.write(chunk)
    if total == 0:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        raise RuntimeError('المصدر أعاد ملفًا فارغًا')
    return total
PREXZY_API_BASE = 'https://prexzyapis.com/download'

def _prexzy_api_response(session, endpoint, video_url):
    """يطلب رابط التنزيل وبيانات الفيديو من Prexzy API."""
    response = session.get(f'{PREXZY_API_BASE}/{endpoint}', params={'url': video_url}, headers={'User-Agent': 'Mozilla/5.0', 'Accept': 'application/json'}, timeout=(15, 45))
    response.raise_for_status()
    payload = response.json()
    if not isinstance(payload, dict) or not payload.get('status'):
        raise RuntimeError(str((payload or {}).get('message') or 'Prexzy API أعاد ردًا غير ناجح')[:200])
    download_url = payload.get('download_url')
    if not isinstance(download_url, str) or not download_url.startswith(('http://', 'https://')):
        raise RuntimeError('Prexzy API لم يُرجع رابط تنزيل صالحًا')
    info = payload.get('info') or {}
    title = re.sub('[\\\\/:*?"<>|]+', '_', str(info.get('title') or 'ملف يوتيوب')).strip()[:120]
    try:
        duration = int(info.get('duration') or 0)
    except (TypeError, ValueError):
        duration = 0
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return (download_url, title, duration)

def _prexzy_download_file(session, download_url, path):
    """ينزل الرابط الموقّع الذي أعاده الـAPI مع حدود وفحص أساسي للحجم."""
    header_sets = [{'User-Agent': 'Mozilla/5.0', 'Accept': '*/*', 'Referer': 'https://prexzyapis.com/'}, {'User-Agent': 'Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36', 'Accept': '*/*', 'Origin': 'https://www.youtube.com', 'Referer': 'https://www.youtube.com/'}, {'User-Agent': 'com.google.android.youtube/19.09.37 (Linux; U; Android 13) gzip', 'Accept': '*/*'}]
    total = 0
    response_cm = None
    last_exc = None
    for headers in header_sets:
        try:
            response_cm = session.get(download_url, headers=headers, stream=True, timeout=(20, 180))
            if response_cm.status_code == 403:
                response_cm.close()
                response_cm = None
                continue
            break
        except Exception as exc:
            last_exc = exc
            response_cm = None
    if response_cm is None:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        raise RuntimeError(f'Prexzy: رابط التحميل رفض الوصول (403) {last_exc or ''}')
    with response_cm as response:
        response.raise_for_status()
        with open(path, 'wb') as output:
            for chunk in response.iter_content(1024 * 1024):
                if chunk:
                    total += len(chunk)
                    if total > SAVEFROM_MAX_BYTES:
                        raise RuntimeError('حجم الملف أكبر من الحد المسموح')
                    output.write(chunk)
    if total < 1024:
        raise RuntimeError('Prexzy API أعاد ملفًا فارغًا أو صغيرًا جدًا')
    return total

def prexzy_download(video_url, media_type='mp3', quality=720, known_meta=None, **_kw):
    """تحميل MP3/MP4 عبر Prexzy فقط؛ في الفيديو نضمّن الصوت لو رجع منفصلًا.
    known_meta مش مستخدمة هنا (Prexzy بيرجّع العنوان/المدة من رد الـ API نفسه
    من غير احتياج لطلب منفصل)، موجودة بس عشان نفس التوقيع زي باقي المصادر."""
    if not _is_video_url(video_url):
        raise ValueError('أرسل رابط YouTube مباشر يبدأ بـ https://')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    os.makedirs('downloads', exist_ok=True)
    session = requests.Session()
    endpoint = 'ytmp3' if media_type == 'mp3' else 'ytmp4'
    download_url, title, duration = _prexzy_api_response(session, endpoint, video_url)
    vid_m = re.search('(?:v=|shorts/|live/|youtu\\.be/)([A-Za-z0-9_-]{6,})', video_url)
    vid = vid_m.group(1) if vid_m else hashlib.sha1(video_url.encode()).hexdigest()[:12]
    final_path = os.path.join('downloads', f'{vid}.{('mp3' if media_type == 'mp3' else 'mp4')}')
    temp_path = final_path + '.api.part'
    audio_path = final_path + '.audio.api.part'
    try:
        _prexzy_download_file(session, download_url, temp_path)
        if media_type == 'mp3':
            if _is_valid_media_file(temp_path, 'mp3'):
                os.replace(temp_path, final_path)
            else:
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', temp_path, '-vn', '-codec:a', 'libmp3lame', '-b:a', '192k', final_path], check=True, timeout=900)
        else:
            has_v, has_a = _av_streams(temp_path)
            if has_v and (not has_a):
                audio_url, _, _ = _prexzy_api_response(session, 'ytmp3', video_url)
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                _prexzy_download_file(session, audio_url, audio_path)
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', temp_path, '-i', audio_path, '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', final_path], check=True, timeout=900)
            else:
                subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', temp_path, '-c', 'copy', '-movflags', '+faststart', final_path], check=True, timeout=900)
        if not _is_valid_media_file(final_path, media_type):
            raise RuntimeError('Prexzy API أعاد ملفًا غير صالح')
        if not _ensure_av_streams(final_path, media_type):
            raise RuntimeError('الملف الناتج ناقص (فيديو/صوت)')
        result = (final_path, title, duration)
        _DOWNLOAD_CACHE[video_url, media_type] = result
        logger.info('Prexzy API | نجح تحميل %s', endpoint)
        return result
    finally:
        for leftover in (temp_path, audio_path):
            try:
                if os.path.exists(leftover):
                    os.remove(leftover)
            except OSError:
                pass
INVIDIOUS_STATIC_INSTANCES = ['https://invidious.f5.si', 'https://invidious.nerdvpn.de', 'https://inv.nadeko.net', 'https://yt.chocolatemoo53.com', 'https://invidious.tiekoetter.com', 'https://iv.melmac.space', 'https://invidious.privacyredirect.com', 'https://invidious.jing.rocks']
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
_INVIDIOUS_INSTANCES = None

def _invidious_instances():
    """يجلب قائمة الـ instances الشغالة لحظيًا من api.invidious.io ويضيف عليها قائمة ثابتة."""
    global _INVIDIOUS_INSTANCES
    if _INVIDIOUS_INSTANCES:
        return _INVIDIOUS_INSTANCES
    instances = []
    try:
        resp = requests.get('https://api.invidious.io/instances.json?sort_by=health', timeout=8)
        for item in resp.json():
            if isinstance(item, list) and len(item) == 2 and isinstance(item[1], dict) and (item[1].get('type') == 'https'):
                instances.append(f'https://{item[0]}')
    except Exception as exc:
        logger.debug('Invidious instances list unavailable: %s', exc)
    for inst in INVIDIOUS_STATIC_INSTANCES:
        if inst not in instances:
            instances.append(inst)
    _INVIDIOUS_INSTANCES = instances[:10]
    return _INVIDIOUS_INSTANCES

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _invidious_download(video_url, media_type='mp3', quality=720):
    vid_m = re.search('(?:v=|shorts/|live/|youtu\\.be/)([A-Za-z0-9_-]{6,})', video_url)
    if not vid_m:
        raise ValueError('رابط يوتيوب غير مفهوم لمصدر Invidious')
    vid = vid_m.group(1)
    os.makedirs('downloads', exist_ok=True)
    title, duration = ('ملف يوتيوب', 0)
    for inst in _invidious_instances()[:4]:
        try:
            info = requests.get(f'{inst}/api/v1/videos/{vid}', timeout=8).json()
            if isinstance(info, dict) and info.get('title'):
                title = re.sub('[\\\\/:*?"<>|]+', '_', str(info['title'])).strip()[:120]
                duration = int(info.get('duration') or 0)
                break
        except Exception:
            continue
    if media_type == 'mp3':
        itags = ['140', '18', '22']
        final_path = os.path.join('downloads', f'{vid}.mp3')
    else:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        itags = (['22'] if int(quality or 0) >= 720 else []) + ['18', '22']
        final_path = os.path.join('downloads', f'{vid}.mp4')
    session = requests.Session()
    last_error = None
    for inst in _invidious_instances():
        for itag in itags:
            temp = final_path + '.part'
            try:
                url = f'{inst}/latest_version?id={vid}&itag={itag}&local=true'
                _plain_download(session, url, temp)
                if not _is_valid_media_file(temp, 'mp4'):
                    raise RuntimeError('الملف الناتج مش وسائط صالحة (غالبًا صفحة خطأ)')
                if media_type == 'mp3':
                    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', temp, '-vn', '-codec:a', 'libmp3lame', '-b:a', '192k', final_path], check=True, timeout=600)
                    os.remove(temp)
                else:
                    os.replace(temp, final_path)
                if not _ensure_av_streams(final_path, media_type):
                    raise RuntimeError('الملف النهائي ناقص (فيديو/صوت)')
                logger.info('Invidious | نجح التحميل من %s (itag %s)', inst, itag)
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                return (final_path, title, duration)
            except Exception as exc:
                last_error = exc
                try:
                    if os.path.exists(temp):
                        os.remove(temp)
                except OSError:
                    pass
    raise RuntimeError(f'Invidious فشل: {last_error}')
PIPED_STATIC_INSTANCES = ['https://pipedapi.kavin.rocks', 'https://api.piped.private.coffee', 'https://pipedapi.reallyaweso.me', 'https://pipedapi.ducks.party', 'https://piped-api.lunar.icu']

def _piped_download(video_url, media_type='mp3', quality=720):
    vid_m = re.search('(?:v=|shorts/|live/|youtu\\.be/)([A-Za-z0-9_-]{6,})', video_url)
    if not vid_m:
        raise ValueError('رابط يوتيوب غير مفهوم لمصدر Piped')
    vid = vid_m.group(1)
    os.makedirs('downloads', exist_ok=True)
    session = requests.Session()
    last_error = None
    for api in PIPED_STATIC_INSTANCES:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            info = requests.get(f'{api}/streams/{vid}', timeout=10).json()
            if not isinstance(info, dict) or info.get('error'):
                raise RuntimeError(str((info or {}).get('message') or 'رد غير متوقع')[:120])
            title = re.sub('[\\\\/:*?"<>|]+', '_', str(info.get('title') or 'ملف يوتيوب')).strip()[:120]
            duration = int(info.get('duration') or 0)
            final_path = os.path.join('downloads', f'{vid}.{('mp3' if media_type == 'mp3' else 'mp4')}')
            if media_type == 'mp3':
                streams = info.get('audioStreams') or []

                def _apref(s):
                    bitrate = int(str(s.get('quality') or '0').replace(' kbps', '') or 0)
                    mime = str(s.get('mimeType') or '')
                    return bitrate + (50 if 'mp4' in mime or 'aac' in mime else 0)
                streams.sort(key=_apref, reverse=True)
            else:
                streams = info.get('videoStreams') or []

                def _vpref(s):
                    res = int(str(s.get('quality') or '0').replace('p', '') or 0)
                    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                    mime = str(s.get('mimeType') or '')
                    score = res if res and res <= int(quality or 720) else 0
                    if 'avc1' in mime:
                        score += 1000
                    if 'mp4' in mime:
                        score += 500
                    if s.get('videoOnly'):
                        score -= 2000
                    return score
                streams.sort(key=_vpref, reverse=True)
            for s in streams[:4]:
                url = s.get('url')
                if not url:
                    continue
                temp = final_path + '.part'
                try:
                    _plain_download(session, url, temp, referer=api)
                    if not _is_valid_media_file(temp, 'mp4'):
                        raise RuntimeError('الملف الناتج مش وسائط صالحة')
                    if media_type == 'mp3':
                        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', temp, '-vn', '-codec:a', 'libmp3lame', '-b:a', '192k', final_path], check=True, timeout=600)
                        os.remove(temp)
                    elif s.get('videoOnly'):
                        audio_url, best_b = (None, -1)
                        for a in info.get('audioStreams') or []:
                            b = int(str(a.get('quality') or '0').replace(' kbps', '') or 0)
                            if b > best_b and a.get('url'):
                                best_b, audio_url = (b, a['url'])
                        if not audio_url:
                            raise RuntimeError('مفيش مسار صوت للدمج')
                        audio_part = final_path + '.audio.part'
                        _plain_download(session, audio_url, audio_part, referer=api)
                        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', temp, '-i', audio_part, '-c', 'copy', '-movflags', '+faststart', final_path], check=True, timeout=900)
                        os.remove(temp)
                        os.remove(audio_part)
                    else:
                        os.replace(temp, final_path)
                    if not _ensure_av_streams(final_path, media_type):
                        raise RuntimeError('الملف النهائي ناقص (فيديو/صوت)')
                    logger.info('Piped | نجح التحميل من %s', api)
                    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                    return (final_path, title, duration)
                except Exception as exc:
                    last_error = exc
                    for leftover in (temp, final_path + '.audio.part'):
                        try:
                            if os.path.exists(leftover):
                                os.remove(leftover)
                        except OSError:
                            pass
        except Exception as exc:
            last_error = exc
    raise RuntimeError(f'Piped فشل: {last_error}')

def _invidious_source(video_url, media_type='mp3', quality=720, **_kw):
    return _invidious_download(video_url, media_type=media_type, quality=quality)

def _piped_source(video_url, media_type='mp3', quality=720, **_kw):
    return _piped_download(video_url, media_type=media_type, quality=quality)
_DOWNLOAD_SOURCES = [('yt-dlp', ytdlp_download), ('Prexzy API fallback', prexzy_download), ('Invidious', _invidious_source), ('Piped', _piped_source)]

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def download_media(video_url, media_type='mp3', quality=720, progress_cb=None, deadline=None, known_meta=None, debug_cb=None):
    """المدخل الموحد للتحميل عبر Prexzy API مع كاش وفحص للملف النهائي.
    المصدر المعلق بيتم تجاوزه تلقائيًا ومفيش يوقف الباقي،
    والنتيجة الناجحة بتتخزن في كاش مؤقت فالأغنية المتكررة بتشتغل فورًا بدون تحميل.
    known_meta: (title, duration) لو جاهزة من نتيجة البحث (_YT_META_CACHE) — بتتمرر
    لـ yt-dlp عشان يلغي فحص بيانات الفيديو المنفصل ويبدأ التحميل على طول.
    debug_cb: بيتمرر لـ yt-dlp عشان يبلّغ بتوقيت كل محاولة تحميل."""
    source_errors = []
    start_ts = time.time()
    per_source_limit = 300 if media_type == 'mp4' else 240
    cached = _DOWNLOAD_CACHE.get((video_url, media_type))
    if cached:
        cached_path = cached[0]
        if os.path.exists(cached_path) and _is_valid_media_file(cached_path, media_type) and _ensure_av_streams(cached_path, media_type):
            logger.info('DOWNLOAD | ⚡ رجّعنا الملف من الكاش (بدون تحميل): %s', cached_path)
            return cached
        _DOWNLOAD_CACHE.pop((video_url, media_type), None)
    if media_type == 'mp4':
        source_list = _DOWNLOAD_SOURCES
    else:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        source_list = _DOWNLOAD_SOURCES
    for source_name, source_fn in source_list:
        if deadline is not None:
            remaining = deadline - (time.time() - start_ts)
            if remaining <= 1:
                source_errors.append((source_name, 'الوقت المتاح خلص قبل الوصول للمصدر'))
                continue
        if progress_cb:
            try:
                progress_cb(source_name)
            except Exception:
                pass
        logger.info('DOWNLOAD | جاري المحاولة عبر المصدر: %s', source_name)
        holder = {}
        finished = threading.Event()
        active_key = (video_url, media_type)

        def _worker(fn=source_fn):
            try:
                holder['result'] = fn(video_url, media_type=media_type, quality=quality, known_meta=known_meta, debug_cb=debug_cb)
            except Exception as exc:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                holder['error'] = exc
            finally:
                finished.set()
        worker = threading.Thread(target=_worker, daemon=True)
        active_entry = {'thread': worker, 'finished': finished}
        with _ACTIVE_DOWNLOADS_LOCK:
            existing = _ACTIVE_DOWNLOADS.get(active_key)
            if existing and (not existing['finished'].is_set()):
                raise RuntimeError('تنزيل آخر للرابط نفسه لا يزال يعمل؛ انتظر اكتماله ثم أعد المحاولة.')
            _ACTIVE_DOWNLOADS[active_key] = active_entry
        worker.start()
        limit_s = per_source_limit if deadline is None else max(1, min(per_source_limit, deadline - (time.time() - start_ts)))
        worker.join(limit_s)
        if worker.is_alive():
            elapsed = time.time() - start_ts
            logger.warning('DOWNLOAD | ⏰ المصدر %s تجاوز %.1f ثانية (الإجمالي %.1f ثانية) — تم تجاوزه', source_name, limit_s, elapsed)
            source_errors.append((source_name, f'تجاوز الحد الزمني ({limit_s:.1f} ثانية)؛ أُوقفت محاولات المصادر الأخرى لتجنب تداخل ملفات التحميل'))
            break
        with _ACTIVE_DOWNLOADS_LOCK:
            if _ACTIVE_DOWNLOADS.get(active_key) is active_entry:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                _ACTIVE_DOWNLOADS.pop(active_key, None)
        if 'result' in holder:
            logger.info('DOWNLOAD | ✅ المصدر %s نجح خلال %.1f ثانية', source_name, time.time() - start_ts)
            return holder['result']
        exc = holder.get('error', 'سبب غير معروف')
        logger.warning('DOWNLOAD | ❌ المصدر %s فشل: %s', source_name, str(exc)[:300])
        source_errors.append((source_name, str(exc)))
    failed_names = ' + '.join((name for name, _ in source_errors))
    first_err = source_errors[0][1] if source_errors else 'سبب غير معروف'
    raise RuntimeError(f'فشلت كل مصادر التحميل ({failed_names}). {first_err}')

def is_allowed_chat(msg):
    return msg.chat.type in ('group', 'supergroup', 'channel')

@bot.message_handler(func=lambda m: bool(m.text) and re.match('^/?(?:يوت|يوتيوب)(?:@[A-Za-z0-9_]+)?(?:\\s+|$)', m.text.strip(), re.I))
@bot.channel_post_handler(func=lambda m: bool(m.text) and re.match('^/?(?:يوت|يوتيوب)(?:@[A-Za-z0-9_]+)?(?:\\s+|$)', m.text.strip(), re.I))
def search_youtube(message):
    log_cmd(message, 'youtube_search')
    if not is_allowed_chat(message):
        mk = types.InlineKeyboardMarkup()
        mk.add(types.InlineKeyboardButton('إضافة البوت للمجموعة', url=f'https://t.me/{BOT_USERNAME}?startgroup=true', style='danger', icon_custom_emoji_id=CE['btn_addgroup']))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        reply_rich_text(message, f'{SEP}\n{ce('ban_on')} البوت يعمل في المجموعات فقط\\.\n{SEP}', reply_markup=mk, parse_mode='MarkdownV2')
        return
    raw_text = message.text.strip()
    query = re.sub('^/?(?:يوت|يوتيوب)(?:@[A-Za-z0-9_]+)?(?:\\s+|$)', '', raw_text, count=1, flags=re.I).strip()
    if not query:
        reply_rich_text(message, f'{ce('warn')} اكتب اسم الأغنية بعد `يوت`\\.', parse_mode='MarkdownV2')
        return
    if contains_explicit_content(query):
        reply_explicit_blocked(message)
        return
    wait_msg = reply_rich_text(message, f'{ce('loading')} جاري البحث\\.\\.\\.', parse_mode='MarkdownV2')
    bot.send_chat_action(message.chat.id, 'typing')
    try:
        results = _youtube_search_multi(query, limit=5)
    except Exception as e:
        try:
            bot.delete_message(message.chat.id, wait_msg.message_id)
        except:
            pass
        reply_rich_text(message, f'{ce('warn')} خطأ: `{esc(str(e))}`', parse_mode='MarkdownV2')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    try:
        bot.delete_message(message.chat.id, wait_msg.message_id)
    except Exception:
        pass
    if not results:
        reply_rich_text(message, f'{ce('warn')} لا توجد نتائج\\.', parse_mode='MarkdownV2')
        return
    mk = types.InlineKeyboardMarkup(row_width=1)
    owner_id = message.from_user.id if getattr(message, 'from_user', None) else 0
    for idx, (title, vid) in enumerate(results, start=1):
        short = title[:38] + '…' if len(title) > 38 else title
        mk.add(dbtn(f'{idx} ‹ {short} ›', 'music2', callback_data=f'ytdl|{vid}|{owner_id}'))
    reply_rich_text(message, f'{SEP}\n{ce('music')} *اختر الأغنية:*\n{SEP}', reply_markup=mk, parse_mode='MarkdownV2')

@bot.callback_query_handler(func=lambda c: c.data.startswith('ytdl|'))
def handle_ytdl_pick(call):
    """المستخدم اختار أغنية من نتائج البحث — "يوت" بقى صوت دايمًا
    (من غير ما يسأل صوت ولا فيديو)، فبنمسح رسالة "اختر الأغنية" على طول
    ونبدأ التحميل فورًا. الاختيار مقصور على صاحب طلب البحث الأصلي بس —
    أي حد تاني في المجموعة يضغط عليه بيتجاهل مع تنبيه ليه."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    parts = call.data.split('|')
    vid = parts[1]
    owner_id = int(parts[2]) if len(parts) > 2 else None
    if owner_id == 0:
        if call.message.chat.type != 'channel' or not is_chat_admin(call.message.chat.id, call.from_user.id):
            answer_callback_no_emoji(call.id, '🚫 الاختيار لمشرفي القناة فقط.', show_alert=True)
            return
    elif owner_id is not None and call.from_user.id != owner_id:
        answer_callback_no_emoji(call.id, '🚫 الأمر ده لصاحب البحث بس، اكتب يوت وابحث بنفسك.', show_alert=True)
        return
    cid = call.message.chat.id
    answer_callback_no_emoji(call.id, '🎵 جاري التحميل...')
    proc_id = call.message.message_id
    try:
        edit_rich_text(f'{ce('loading')} *جاري تحميل الأغنية\\.\\.\\.*', cid, proc_id, parse_mode='MarkdownV2')
    except Exception:
        try:
            edit_rich_caption(f'{ce('loading')} *جاري تحميل الأغنية\\.\\.\\.*', cid, proc_id, parse_mode='MarkdownV2')
        except Exception:
            proc_id = None
            try:
                bot.delete_message(cid, call.message.message_id)
            except Exception:
                pass
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    threading.Thread(target=_do_ytdl_download, args=(cid, vid, call.from_user, proc_id), daemon=True).start()

def _do_ytdl_download(cid, vid, from_user, proc_id=None):
    """تحميل الأغنية عبر أمر يوت وبعتها كملف صوتي في الشات فقط —
    من غير ما تتشغل في اتصال المجموعة (الحساب المساعد).
    proc_id (اختياري): آيدي رسالة "اختر الأغنية" اللي اتعدّلت لحالة تحميل
    بالفعل في handle_ytdl_pick — لو مش موجودة (فشل التعديل) بنبعت وحدة جديدة."""
    started_at = time.time()
    if proc_id is None:
        try:
            wait = send_rich_text(cid, f'{ce('loading')} *جاري تحميل الأغنية\\.\\.\\.*', parse_mode='MarkdownV2')
            proc_id = wait.message_id
        except Exception:
            pass
    url = f'https://www.youtube.com/watch?v={vid}'
    _used_source = {'name': 'Prexzy API'}

    def _progress(source_name):
        _used_source['name'] = source_name
        if proc_id:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            try:
                edit_rich_text(f'{ce('loading')} *جاري تحميل الأغنية\\.\\.\\.*', cid, proc_id, parse_mode='MarkdownV2')
            except Exception:
                pass
    try:
        meta_pre = _YT_META_CACHE.get(vid, {})
        _dl_t0 = time.time()
        _attempts_log = []
        saved_path, title_raw, dur = download_media(url, media_type='mp3', quality=720, progress_cb=_progress, deadline=240, known_meta=(meta_pre.get('title'), meta_pre.get('duration')), debug_cb=_attempts_log.append)
        _dl_elapsed = time.time() - _dl_t0
        logger.info('يوت | ⏱️ مرحلة التحميل (yt-dlp/Prexzy + تحويل mp3): %.1f ثانية', _dl_elapsed)
        filename = f'{vid}{os.path.splitext(saved_path)[1] or '.mp3'}'
        if os.path.abspath(saved_path) != os.path.abspath(filename):
            os.replace(saved_path, filename)
        if not os.path.exists(filename) or os.path.getsize(filename) == 0:
            raise FileNotFoundError('الملف فارغ')
        meta_cached = _YT_META_CACHE.get(vid, {})
        if not title_raw or title_raw.strip() in ('ملف YouTube', 'ملف يوتيوب', ''):
            title_raw = meta_cached.get('title') or title_raw or 'ملف يوتيوب'
        if not dur:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            dur = meta_cached.get('duration') or 0
        thumbnail_url = _youtube_thumbnail_url(vid)
        d = load_admin_data()
        bot.send_chat_action(cid, 'upload_audio')
        caption = f'⌯︙ Done : @{BOT_USERNAME}'
        sent_via_edit = False
        _up_t0 = time.time()
        if proc_id:
            try:
                with open(filename, 'rb') as audio:
                    media = types.InputMediaAudio(audio, caption=caption, title=title_raw)
                    edit_rich_media(media, cid, proc_id)
                sent_via_edit = True
            except Exception:
                sent_via_edit = False
        if not sent_via_edit:
            with open(filename, 'rb') as audio:
                send_rich_media_audio(cid, audio, title=title_raw, caption=caption)
        _up_elapsed = time.time() - _up_t0
        logger.info('يوت | ⏱️ مرحلة الرفع لتليجرام (%s): %.1f ثانية', 'edit' if sent_via_edit else 'send جديد', _up_elapsed)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        _NOW_PLAYING.setdefault(cid, {}).update({'requested_by': from_user.id, 'query': title_raw, 'duration': int(dur or 0)})
        _notify_admin_youtube(cid, from_user, title_raw, url, _used_source['name'], time.time() - started_at, 'نجح', title=title_raw, stage_times={'تحميل': _dl_elapsed, 'رفع': _up_elapsed, 'محاولات': ' '.join(_attempts_log) if _attempts_log else 'محاولة واحدة'})
        _notify_admin_play(cid, title_raw, 'يوت', _used_source['name'])
        try:
            os.remove(filename)
        except Exception:
            pass
        if proc_id and (not sent_via_edit):
            try:
                bot.delete_message(cid, proc_id)
            except Exception:
                pass
    except Exception as e:
        _notify_admin_youtube(cid, from_user, '', url, _used_source['name'], time.time() - started_at, 'فشل', error_text=str(e))
        if proc_id:
            try:
                bot.delete_message(cid, proc_id)
            except Exception:
                pass
        send_rich_text(cid, f'{ce('warn')} خطأ في التحميل: `{esc(str(e))}`', parse_mode='MarkdownV2')
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
auto_talk_groups = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تفعيل التحدث التلقائي', 'تفعيل التحدث'))
def enable_auto_talk(msg):
    if not require_group_admin(msg):
        return
    auto_talk_groups[msg.chat.id] = True
    reply_rich_text(msg, f'{ce('robot')} تم تفعيل وضع التحدث التلقائي\\.\n{ce('chat')} البوت سيرد الآن على كل رسالة\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الغاء التحدث التلقائي', 'إلغاء التحدث التلقائي', 'تعطيل التحدث'))
def disable_auto_talk(msg):
    if not require_group_admin(msg):
        return
    auto_talk_groups[msg.chat.id] = False
    reply_rich_text(msg, f'{ce('shield')} تم إيقاف وضع التحدث التلقائي\\.', parse_mode='MarkdownV2')
group_force_sub = {}
group_bot_channel = {}
group_bot_group = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تفعيل الاشتراك الإجباري',))
def enable_group_force_sub(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not require_group_admin(msg):
        return
    group_force_sub[msg.chat.id] = True
    reply_rich_text(msg, f'{ce('lock2')} *تم تفعيل الاشتراك الإجباري في الجروب\\.*\n{ce('bolt')} *الأعضاء الجدد لازم يشتركوا في القناة المعينة*\n{ce('bulb')} *عيّن القناة بـ:* `تعيين قناة البوت`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تعطيل الاشتراك الإجباري',))
def disable_group_force_sub(msg):
    if not require_group_admin(msg):
        return
    group_force_sub[msg.chat.id] = False
    reply_rich_text(msg, f'{ce('check')} *تم تعطيل الاشتراك الإجباري\\.*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and (m.text.strip().startswith('تعيين قناة البوت') or m.text.strip() == 'تعيين قناة'))
def set_bot_channel(msg):
    if not require_group_admin(msg):
        return
    parts = msg.text.strip().split(None, 3)
    username = None
    if len(parts) >= 3 and parts[-1].startswith('@'):
        username = parts[-1]
    elif msg.reply_to_message and getattr(msg.reply_to_message, 'forward_from_chat', None):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        username = '@' + (msg.reply_to_message.forward_from_chat.username or '')
    if not username:
        reply_rich_text(msg, f'{ce('bulb')} *الصيغة:* `تعيين قناة البوت @username`\n{ce('bolt')} *أو ابعت الأمر وأنت رادّ على بوست من القناة*', parse_mode='MarkdownV2')
        return
    try:
        chat = bot.get_chat(username)
        title = chat.title or username
    except Exception:
        title = username
    group_bot_channel[msg.chat.id] = {'username': username, 'title': title}
    reply_rich_text(msg, f'{ce('check')} *تم تعيين قناة البوت:* *{esc(title)}*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and (m.text.strip().startswith('تعيين مجموعة البوت') or m.text.strip() == 'تعيين مجموعة'))
def set_bot_group(msg):
    if not require_group_admin(msg):
        return
    parts = msg.text.strip().split(None, 3)
    username = None
    if len(parts) >= 3 and parts[-1].startswith('@'):
        username = parts[-1]
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not username:
        username = f'@{msg.chat.username}' if msg.chat.username else str(msg.chat.id)
        title = msg.chat.title or 'هذا الجروب'
    else:
        try:
            chat = bot.get_chat(username)
            title = chat.title or username
        except Exception:
            title = username
    group_bot_group[msg.chat.id] = {'username': username, 'title': title}
    reply_rich_text(msg, f'{ce('check')} *تم تعيين مجموعة البوت:* *{esc(title)}*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'كتم')
def cmd_mute(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        bot.restrict_chat_member(msg.chat.id, t.id, can_send_messages=False)
        _add_group_record('muted_log', msg.chat.id, t.id, t.first_name)
        mk = types.InlineKeyboardMarkup()
        mk.row(types.InlineKeyboardButton(text=f'🔊 إلغاء الكتم', callback_data=f'unmute_{msg.chat.id}_{t.id}', style='primary', icon_custom_emoji_id=CE['mute_off']))
        reply_rich_text(msg, f'{ce('mute_on')} تم كتم *{esc(t.first_name)}*\\.\n{ce('info_box')} الآيدي: `{t.id}`', reply_markup=mk, parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.callback_query_handler(func=lambda c: c.data.startswith('unmute_'))
def cb_unmute(call):
    parts = call.data.split('_')
    chat_id, user_id = (int(parts[1]), int(parts[2]))
    if not is_chat_admin(chat_id, call.from_user.id):
        answer_callback_no_emoji(call.id, '🚫 للمشرفين فقط!', show_alert=True)
        return
    try:
        bot.restrict_chat_member(chat_id, user_id, can_send_messages=True, can_send_media_messages=True, can_send_other_messages=True, can_add_web_page_previews=True)
        _remove_group_record('muted_log', chat_id, user_id)
        answer_callback_no_emoji(call.id, '✅ تم إلغاء الكتم')
        safe_edit(chat_id, call.message.message_id, f'{ce('mute_off')} تم إلغاء الكتم بواسطة *{esc(call.from_user.first_name)}*\\.', None)
    except Exception as e:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        answer_callback_no_emoji(call.id, f'خطأ: {e}', show_alert=True)

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الغاء كتم', 'إلغاء كتم', 'الغاء تقييد', 'إلغاء تقييد'))
def cmd_unmute(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    try:
        bot.restrict_chat_member(msg.chat.id, t.id, can_send_messages=True, can_send_media_messages=True, can_send_other_messages=True, can_add_web_page_previews=True)
        _remove_group_record('muted_log', msg.chat.id, t.id)
        reply_rich_text(msg, f'{ce('mute_off')} تم فك الكتم عن *{esc(t.first_name)}*\\.', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'تقييد')
def cmd_restrict(msg):
    if not require_group_admin(msg):
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    t = require_target(msg)
    if not t:
        return
    try:
        bot.restrict_chat_member(msg.chat.id, t.id, can_send_messages=True, can_send_media_messages=False, can_send_other_messages=False, can_add_web_page_previews=False)
        reply_rich_text(msg, f'{ce('no_entry')} تم تقييد *{esc(t.first_name)}*\\.', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'حظر')
def cmd_ban(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    try:
        bot.ban_chat_member(msg.chat.id, t.id)
        _add_group_record('group_bans', msg.chat.id, t.id, t.first_name)
        mk = types.InlineKeyboardMarkup()
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        mk.row(types.InlineKeyboardButton(text='✅ إلغاء الحظر', callback_data=f'unban_{msg.chat.id}_{t.id}', style='primary', icon_custom_emoji_id=CE['ban_off']))
        reply_rich_text(msg, f'{ce('ban_on')} تم حظر *{esc(t.first_name)}*\\.\n{ce('info_box')} الآيدي: `{t.id}`', reply_markup=mk, parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.callback_query_handler(func=lambda c: c.data.startswith('unban_'))
def cb_unban_btn(call):
    parts = call.data.split('_')
    chat_id, user_id = (int(parts[1]), int(parts[2]))
    if not is_chat_admin(chat_id, call.from_user.id):
        answer_callback_no_emoji(call.id, '🚫 للمشرفين فقط!', show_alert=True)
        return
    try:
        bot.unban_chat_member(chat_id, user_id, only_if_banned=True)
        _remove_group_record('group_bans', chat_id, user_id)
        answer_callback_no_emoji(call.id, '✅ تم إلغاء الحظر')
        safe_edit(chat_id, call.message.message_id, f'{ce('ban_off')} تم إلغاء الحظر بواسطة *{esc(call.from_user.first_name)}*\\.', None)
    except Exception as e:
        answer_callback_no_emoji(call.id, f'خطأ: {e}', show_alert=True)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الغاء حظر', 'إلغاء حظر'))
def cmd_unban(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    try:
        bot.unban_chat_member(msg.chat.id, t.id, only_if_banned=True)
        _remove_group_record('group_bans', msg.chat.id, t.id)
        reply_rich_text(msg, f'{ce('ban_off')} تم إلغاء حظر *{esc(t.first_name)}*\\.', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('المحظورين', 'المحظورين في الجروب'))
def cmd_banned_text(msg):
    if not require_group_admin(msg):
        return
    recs = [r for r in load_admin_data().get('group_bans', []) if r.get('chat_id') == msg.chat.id]
    if not recs:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        reply_rich_text(msg, f'{ce('pack_shield_1')} *المحظورين:* لا يوجد محظورون حاليًا', parse_mode='MarkdownV2')
        return
    lines = [f'{ce('pack_shield_1')} *المحظورين:* {len(recs)}']
    lines.extend((f'{ce('pack_user_1')} *{esc(r.get('name', '—'))}* — `{r.get('user_id')}`' for r in recs))
    reply_rich_text(msg, '\n'.join(lines), parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('المكتومين', 'المكتومين في الجروب'))
def cmd_muted_text(msg):
    if not require_group_admin(msg):
        return
    recs = [r for r in load_admin_data().get('muted_log', []) if r.get('chat_id') == msg.chat.id]
    if not recs:
        reply_rich_text(msg, f'{ce('pack_mute')} *المكتومين:* لا يوجد مكتومون حاليًا', parse_mode='MarkdownV2')
        return
    lines = [f'{ce('pack_mute')} *المكتومين:* {len(recs)}']
    lines.extend((f'{ce('pack_user_1')} *{esc(r.get('name', '—'))}* — `{r.get('user_id')}`' for r in recs))
    reply_rich_text(msg, '\n'.join(lines), parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('مسح المكتومين', 'مسح كل المكتومين'))
def cmd_clear_all_muted(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not require_group_admin(msg):
        return
    recs = [r for r in load_admin_data().get('muted_log', []) if r.get('chat_id') == msg.chat.id]
    if not recs:
        reply_rich_text(msg, f'{ce('pack_mute')} *لا يوجد مكتومين في الجروب ده حاليًا\\.*', parse_mode='MarkdownV2')
        return
    done, failed = _clear_all_muted(msg.chat.id)
    txt = f'{ce('trash')} *تم فك الكتم عن {done} عضو\\.*'
    if failed:
        txt += f'\n{ce('triangle')} *تعذّر مع:* {esc(', '.join(failed))}'
    reply_rich_text(msg, txt, parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'طرد')
def cmd_kick(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        bot.ban_chat_member(msg.chat.id, t.id)
        bot.unban_chat_member(msg.chat.id, t.id, only_if_banned=True)
        _add_group_record('group_kicks', msg.chat.id, t.id, t.first_name)
        reply_rich_text(msg, f'{ce('kick')} تم طرد *{esc(t.first_name)}*\\.', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('المطرودين', 'المطرودين في الجروب'))
def cmd_kicked_text(msg):
    if not require_group_admin(msg):
        return
    recs = [r for r in load_admin_data().get('group_kicks', []) if r.get('chat_id') == msg.chat.id]
    if not recs:
        reply_rich_text(msg, f'{ce('kick')} *المطرودين:* لا يوجد مطرودون حاليًا', parse_mode='MarkdownV2')
        return
    lines = [f'{ce('kick')} *المطرودين:* {len(recs)}']
    lines.extend((f'{ce('pack_user_1')} *{esc(r.get('name', '—'))}* — `{r.get('user_id')}`' for r in recs))
    reply_rich_text(msg, '\n'.join(lines), parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('مسح المطرودين', 'مسح كل المطرودين'))
def cmd_clear_all_kicked(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not require_group_admin(msg):
        return
    recs = [r for r in load_admin_data().get('group_kicks', []) if r.get('chat_id') == msg.chat.id]
    if not recs:
        reply_rich_text(msg, f'{ce('kick')} *لا يوجد مطرودين في الجروب ده حاليًا\\.*', parse_mode='MarkdownV2')
        return
    for r in recs:
        _remove_group_record('group_kicks', msg.chat.id, r['user_id'])
    reply_rich_text(msg, f'{ce('trash')} *تم مسح سجل المطرودين \\({len(recs)}\\)\\.*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'رفع مشرف')
def cmd_promote(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    try:
        member_check = bot.get_chat_member(msg.chat.id, t.id)
        if member_check.status in ('administrator', 'creator'):
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            fname = t.first_name
            already_mk = types.InlineKeyboardMarkup()
            already_mk.row(types.InlineKeyboardButton(text='تعديل الصلاحيات', callback_data=f'prm_edit_{msg.chat.id}_{t.id}', style='primary', icon_custom_emoji_id=CE['cogwheel']))
            reply_rich_text(msg, f'*{ce('triangle')} [{fname}](tg://user?id={t.id}) موجود في قائمة الادمنية بالفعل\\!*\n*{ce('bulb')} اضغط الزر أدناه لتعديل صلاحياته*', reply_markup=already_mk, parse_mode='MarkdownV2')
            return
    except Exception:
        pass
    cid = msg.chat.id
    uid = t.id
    name = esc(t.first_name)
    _promote_selections[f'{cid}_{uid}'] = {'change_info': False, 'delete_messages': True, 'restrict_members': True, 'invite_users': True, 'pin_messages': True, 'manage_video_chats': True, 'manage_stories': True, 'promote_members': False}
    mk = types.InlineKeyboardMarkup(row_width=1)
    perms_map = [('change_info', 'تغيير معلومات المجموعة', 'cogwheel'), ('delete_messages', 'حذف رسائل', 'trash'), ('restrict_members', 'حظر اعضاء', 'ban_on'), ('invite_users', 'دعوة اعضاء', 'handshake'), ('pin_messages', 'تثبيت الرسائل', 'flag_in'), ('manage_video_chats', 'إدارة المكالمات', 'mic'), ('manage_stories', 'إدارة الستوريات', 'play_btn'), ('promote_members', 'إضافة مشرفين', 'medal')]
    sel = _promote_selections[f'{cid}_{uid}']
    for perm_key, perm_label, perm_icon in perms_map:
        default_val = sel.get(perm_key, False)
        state_icon = '✅' if default_val else '❌'
        mk.add(types.InlineKeyboardButton(text=f'{state_icon} {perm_label}', callback_data=f'prm_tog_{cid}_{uid}_{perm_key}', style='primary' if default_val else 'danger', icon_custom_emoji_id=CE[perm_icon]))
    mk.row(types.InlineKeyboardButton(text='رفع مشرف', callback_data=f'prm_do_{cid}_{uid}', style='primary', icon_custom_emoji_id=CE['rocket']), types.InlineKeyboardButton(text='إلغاء', callback_data='prm_cancel', style='danger', icon_custom_emoji_id=CE['redx']))
    reply_rich_text(msg, f'{ce('medal')} *اختر صلاحيات المشرف:*\n\n{ce('eyes')} الاسم: *{name}*\n{ce('info_box')} الآيدي: `{uid}`\n\n{ce('bulb')} اضغط على الصلاحية عشان تفعّلها أو تلغيها', reply_markup=mk, parse_mode='MarkdownV2')
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
_promote_selections = {}

@bot.callback_query_handler(func=lambda c: c.data.startswith('prm_tog_'))
def cb_promote_toggle(call):
    parts = call.data.split('_')
    cid = int(parts[2])
    uid = int(parts[3])
    perm_key = '_'.join(parts[4:])
    key = f'{cid}_{uid}'
    if not is_chat_admin(cid, call.from_user.id):
        answer_callback_no_emoji(call.id, 'للمشرفين فقط!', show_alert=True)
        return
    sel = _promote_selections.get(key, {})
    sel[perm_key] = not sel.get(perm_key, False)
    _promote_selections[key] = sel
    state = '✅' if sel[perm_key] else '❌'
    answer_callback_no_emoji(call.id, f'{state} تم التغيير')
    perms_map = [('change_info', 'تغيير معلومات المجموعة', 'cogwheel'), ('delete_messages', 'حذف رسائل', 'trash'), ('restrict_members', 'حظر اعضاء', 'ban_on'), ('invite_users', 'دعوة اعضاء', 'handshake'), ('pin_messages', 'تثبيت الرسائل', 'flag_in'), ('manage_video_chats', 'إدارة المكالمات', 'mic'), ('manage_stories', 'إدارة الستوريات', 'play_btn'), ('promote_members', 'إضافة مشرفين', 'medal')]
    mk = types.InlineKeyboardMarkup(row_width=1)
    for pk, plabel, picon in perms_map:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        state_icon = '✅' if sel.get(pk, False) else '❌'
        mk.add(types.InlineKeyboardButton(text=f'{state_icon} {plabel}', callback_data=f'prm_tog_{cid}_{uid}_{pk}', style='primary' if sel.get(pk, False) else 'danger', icon_custom_emoji_id=CE[picon]))
    mk.row(types.InlineKeyboardButton(text='رفع مشرف', callback_data=f'prm_do_{cid}_{uid}', style='primary', icon_custom_emoji_id=CE['rocket']), types.InlineKeyboardButton(text='إلغاء', callback_data='prm_cancel', style='danger', icon_custom_emoji_id=CE['redx']))
    try:
        edit_rich_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=mk)
    except Exception:
        pass

@bot.callback_query_handler(func=lambda c: c.data.startswith('prm_do_'))
def cb_promote_do(call):
    parts = call.data.split('_')
    cid = int(parts[2])
    uid = int(parts[3])
    key = f'{cid}_{uid}'
    if not is_chat_admin(cid, call.from_user.id):
        answer_callback_no_emoji(call.id, 'للمشرفين فقط!', show_alert=True)
        return
    sel = _promote_selections.get(key, {})
    try:
        bot.promote_chat_member(cid, uid, can_change_info=sel.get('change_info', False), can_delete_messages=sel.get('delete_messages', True), can_restrict_members=sel.get('restrict_members', True), can_invite_users=sel.get('invite_users', True), can_pin_messages=sel.get('pin_messages', True), can_manage_video_chats=sel.get('manage_video_chats', True), can_promote_members=sel.get('promote_members', False))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            member = bot.get_chat_member(cid, uid)
            fname = member.user.first_name
            mention_link = f'[{fname}](tg://user?id={uid})'
        except Exception:
            fname = str(uid)
            mention_link = f'`{uid}`'
        lines = [f'*{ce('rocket')} تم رفع* [{fname}](tg://user?id={uid}) *ادمن بنجاح\\!* {ce('sparkles')}']
        edit_mk = types.InlineKeyboardMarkup()
        edit_mk.row(types.InlineKeyboardButton(text='تعديل الصلاحيات', callback_data=f'prm_edit_{cid}_{uid}', style='primary', icon_custom_emoji_id=CE['cogwheel']))
        _promote_selections.pop(key, None)
        _promote_selections[f'done_{cid}_{uid}'] = {'change_info': sel.get('change_info', False), 'delete_messages': sel.get('delete_messages', True), 'restrict_members': sel.get('restrict_members', True), 'invite_users': sel.get('invite_users', True), 'pin_messages': sel.get('pin_messages', True), 'manage_video_chats': sel.get('manage_video_chats', True), 'manage_stories': sel.get('manage_stories', True), 'promote_members': sel.get('promote_members', False)}
        safe_edit(cid, call.message.message_id, '\n'.join(lines), edit_mk)
        answer_callback_no_emoji(call.id, '✅ تم الرفع بنجاح!')
    except Exception as e:
        err_str = str(e)
        if 'CHAT_ADMIN_REQUIRED' in err_str:
            msg_err = f'{ce('shield')} *البوت لازم يكون أدمن بصلاحية إضافة مشرفين\\!*\n{ce('bulb')} *روح إعدادات المجموعة وارفع البوت أدمن وفعّل له صلاحية* *إضافة مشرفين*'
        elif 'USER_NOT_PARTICIPANT' in err_str:
            msg_err = f'{ce('triangle')} *المستخدم ده مش في المجموعة\\!*'
        elif 'PARTICIPANT_ID_INVALID' in err_str:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            msg_err = f'{ce('triangle')} *معرّف المستخدم غير صحيح\\!*'
        else:
            msg_err = f'{ce('triangle')} *تعذر الرفع\\!*\n{ce('bulb')} `{esc(err_str[:120])}`'
        try:
            safe_edit(cid, call.message.message_id, msg_err, None)
        except Exception:
            pass
        answer_callback_no_emoji(call.id, '❌ فشل الرفع', show_alert=True)

@bot.callback_query_handler(func=lambda c: c.data == 'prm_cancel')
def cb_promote_cancel(call):
    answer_callback_no_emoji(call.id, 'تم الإلغاء')
    try:
        bot.delete_message(call.message.chat.id, call.message.message_id)
    except Exception:
        pass

@bot.callback_query_handler(func=lambda c: c.data.startswith('prm_edit_'))
def cb_promote_edit(call):
    """تعديل صلاحيات مشرف بعد رفعه"""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    parts = call.data.split('_')
    cid = int(parts[2])
    uid = int(parts[3])
    if not is_chat_admin(cid, call.from_user.id):
        answer_callback_no_emoji(call.id, 'للمشرفين فقط!', show_alert=True)
        return
    answer_callback_no_emoji(call.id)
    done_key = f'done_{cid}_{uid}'
    sel = _promote_selections.get(done_key, {'change_info': False, 'delete_messages': True, 'restrict_members': True, 'invite_users': True, 'pin_messages': True, 'manage_video_chats': True, 'manage_stories': True, 'promote_members': False})
    key = f'{cid}_{uid}'
    _promote_selections[key] = dict(sel)
    try:
        member = bot.get_chat_member(cid, uid)
        uname = esc(member.user.first_name)
    except Exception:
        uname = f'`{uid}`'
    perms_map = [('change_info', 'تغيير معلومات المجموعة', 'cogwheel'), ('delete_messages', 'حذف رسائل', 'trash'), ('restrict_members', 'حظر اعضاء', 'ban_on'), ('invite_users', 'دعوة اعضاء', 'handshake'), ('pin_messages', 'تثبيت الرسائل', 'flag_in'), ('manage_video_chats', 'إدارة المكالمات', 'mic'), ('manage_stories', 'إدارة الستوريات', 'play_btn'), ('promote_members', 'إضافة مشرفين', 'medal')]
    mk = types.InlineKeyboardMarkup(row_width=1)
    for pk, plabel, picon in perms_map:
        state_icon = '✅' if sel.get(pk, False) else '❌'
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        mk.add(types.InlineKeyboardButton(text=f'{state_icon} {plabel}', callback_data=f'prm_tog_{cid}_{uid}_{pk}', style='primary' if sel.get(pk, False) else 'danger', icon_custom_emoji_id=CE[picon]))
    mk.row(types.InlineKeyboardButton(text='حفظ التعديلات', callback_data=f'prm_do_{cid}_{uid}', style='primary', icon_custom_emoji_id=CE['rocket']), types.InlineKeyboardButton(text='إلغاء', callback_data='prm_cancel', style='danger', icon_custom_emoji_id=CE['redx']))
    safe_edit(cid, call.message.message_id, f'{ce('cogwheel')} *تعديل صلاحيات المشرف:*\n\n{ce('eyes')} الاسم: *{uname}*\n{ce('info_box')} الآيدي: `{uid}`\n\n{ce('bulb')} اضغط على الصلاحية عشان تفعّلها أو تلغيها', mk)

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'تنزيل مشرف')
def cmd_demote(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    fname = t.first_name
    try:
        member_check = bot.get_chat_member(msg.chat.id, t.id)
        if member_check.status == 'creator':
            reply_rich_text(msg, f'*{ce('trophy')} [{fname}](tg://user?id={t.id}) هو مالك المجموعة، مش ممكن تنزيله\\!*', parse_mode='MarkdownV2')
            return
        if member_check.status != 'administrator':
            reply_rich_text(msg, f'*{ce('bulb')} [{fname}](tg://user?id={t.id}) مش مشرف أصلاً\\!*', parse_mode='MarkdownV2')
            return
    except Exception:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        pass
    try:
        bot.promote_chat_member(msg.chat.id, t.id, can_change_info=False, can_delete_messages=False, can_invite_users=False, can_restrict_members=False, can_pin_messages=False, can_promote_members=False, can_manage_video_chats=False)
        reply_rich_text(msg, f'*{ce('sparkles')} تم تنزيل [{fname}](tg://user?id={t.id}) من الإشراف بنجاح\\!*', parse_mode='MarkdownV2')
    except Exception as e:
        err_str = str(e)
        if 'CHAT_ADMIN_REQUIRED' in err_str:
            reply_rich_text(msg, f'*{ce('shield')} البوت لازم يكون أدمن بصلاحية إضافة مشرفين عشان ينزّل مشرف\\!*', parse_mode='MarkdownV2')
        elif 'USER_NOT_PARTICIPANT' in err_str:
            reply_rich_text(msg, f'*{ce('triangle')} المستخدم ده مش في المجموعة\\!*', parse_mode='MarkdownV2')
        else:
            reply_rich_text(msg, f'*{ce('triangle')} تعذر التنزيل\\!*\n`{esc(err_str[:120])}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'مسح')
def cmd_delete(msg):
    if not require_group_admin(msg):
        return
    if not msg.reply_to_message:
        reply_rich_text(msg, f'{ce('warn')} يجب الرد على الرسالة المطلوب حذفها\\.', parse_mode='MarkdownV2')
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        bot.delete_message(msg.chat.id, msg.reply_to_message.message_id)
        bot.delete_message(msg.chat.id, msg.message_id)
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر الحذف: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('مسح ') and m.text.strip()[4:].strip().isdigit())
def cmd_purge_n(msg):
    if not require_group_admin(msg):
        return
    n = min(int(msg.text.strip()[4:].strip()), 200)
    cid = msg.chat.id
    mid = msg.message_id
    deleted = 0
    ids_to_delete = list(range(mid, max(mid - n - 1, 0), -1))

    def do_delete(message_id):
        nonlocal deleted
        for attempt in range(3):
            try:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                bot.delete_message(cid, message_id)
                deleted += 1
                return
            except telebot.apihelper.ApiTelegramException as e:
                if getattr(e, 'result_json', None) and e.result_json.get('parameters', {}).get('retry_after'):
                    time.sleep(e.result_json['parameters']['retry_after'])
                    continue
                return
            except Exception:
                return
    for message_id in ids_to_delete:
        do_delete(message_id)
        time.sleep(0.05)
    try:
        send_rich_text(cid, f'{ce('trash')} *تم حذف {deleted} رسالة بنجاح\\!*', parse_mode='MarkdownV2')
    except Exception:
        pass

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تثبيت',))
def cmd_pin(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not require_group_admin(msg):
        return
    if not msg.reply_to_message:
        reply_rich_text(msg, f'{ce('warn')} لازم ترد على الرسالة المطلوب تثبيتها\\.', parse_mode='MarkdownV2')
        return
    try:
        bot.pin_chat_message(msg.chat.id, msg.reply_to_message.message_id)
        reply_rich_text(msg, f'{ce('flag_in')} تم تثبيت الرسالة\\.', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('فض تثبيت', 'الغاء التثبيت'))
def cmd_unpin(msg):
    if not require_group_admin(msg):
        return
    try:
        if msg.reply_to_message:
            bot.unpin_chat_message(msg.chat.id, msg.reply_to_message.message_id)
        else:
            bot.unpin_all_chat_messages(msg.chat.id)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        reply_rich_text(msg, f'{ce('flag_in')} تم فض التثبيت\\.', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('قفل المجموعه', 'قفل المجموعة', 'قفل الجروب'))
def cmd_lock_group(msg):
    if not require_group_admin(msg):
        return
    try:
        bot.set_chat_permissions(msg.chat.id, types.ChatPermissions(can_send_messages=False))
        reply_rich_text(msg, f'{ce('lock')} تم قفل المجموعة، الكتابة للإدمن فقط\\.', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('فتح المجموعه', 'فتح المجموعة', 'فتح الجروب'))
def cmd_unlock_group(msg):
    if not require_group_admin(msg):
        return
    try:
        bot.set_chat_permissions(msg.chat.id, types.ChatPermissions(can_send_messages=True, can_send_media_messages=True, can_send_other_messages=True, can_add_web_page_previews=True, can_invite_users=True))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        reply_rich_text(msg, f'{ce('lock2')} تم فتح المجموعة للجميع\\.', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('ا', 'ايدي', 'الايدي', 'معرفي', 'آيدي'))
def cmd_id(msg):
    target = msg.reply_to_message.from_user if msg.reply_to_message and msg.reply_to_message.from_user else msg.from_user
    if not target:
        return
    username = getattr(target, 'username', None)
    username_text = '@' + username if username else 'لا يوجد'
    count_data = load_admin_data().get('user_message_counts', {})
    try:
        message_count = int(count_data.get(str(target.id), 0))
    except (TypeError, ValueError, AttributeError):
        message_count = 0
    status = 'Owner' if is_developer(target.id) else 'عضو'
    if is_group(msg) and not is_developer(target.id):
        try:
            member_status = bot.get_chat_member(msg.chat.id, target.id).status
            status = {'creator': 'Owner', 'administrator': 'المشرف', 'member': 'عضو', 'restricted': 'مقيّد', 'left': 'غادر', 'kicked': 'محظور'}.get(member_status, status)
        except Exception:
            pass
    # #game مرادف إضافي لعدد الرسائل حسب طلب المستخدم.
    caption = (
        f"🆔 الآيدي: {target.id}\n"
        f"💬 الرسائل: {message_count}\n"
        f"👤 الحالة: {esc(status)}\n"
        f"🔗 اليوزر: {esc(username_text)}\n"
        f"🎮 الألعاب: {message_count}"
    )
    try:
        photos = bot.get_user_profile_photos(target.id, limit=1)
        if photos and photos.total_count and photos.photos and photos.photos[0]:
            bot.send_photo(msg.chat.id, photos.photos[0][-1].file_id, caption=caption, reply_to_message_id=msg.message_id)
            return
    except Exception as exc:
        logger.warning('USER_PROFILE_PHOTO | تعذر جلب صورة المستخدم %s: %s', target.id, exc)
    reply_rich_text(msg, caption, reply_to_message_id=msg.message_id)

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('ص', 'صورتي'))
def cmd_my_photo(msg):
    target = msg.reply_to_message.from_user if msg.reply_to_message and msg.reply_to_message.from_user else msg.from_user
    if not target:
        return
    try:
        photos = bot.get_user_profile_photos(target.id, limit=1)
        if photos and photos.total_count and photos.photos and photos.photos[0]:
            bot.send_photo(msg.chat.id, photos.photos[0][-1].file_id, reply_to_message_id=msg.message_id)
        else:
            reply_rich_text(msg, 'ما عندك صورة حساب ظاهرة.')
    except Exception as exc:
        logger.warning('USER_PHOTO | تعذر جلب صورة المستخدم %s: %s', target.id, exc)
        reply_rich_text(msg, 'تعذر جلب صورة الحساب حالياً.')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'المشرفين')
def cmd_admins(msg):
    if not is_group(msg):
        reply_rich_text(msg, f'{ce('ban_on')} يعمل داخل المجموعات فقط\\.', parse_mode='MarkdownV2')
        return
    try:
        admins = bot.get_chat_administrators(msg.chat.id)
        lines = [f'{ce('medal')} *「 قائمة المشرفين 」*', f'{SEP}']
        owners = [a for a in admins if a.status == 'creator' and (not a.user.is_bot)]
        mods = [a for a in admins if a.status == 'administrator' and (not a.user.is_bot)]
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        bots_a = [a for a in admins if a.user.is_bot]
        if owners:
            lines.append(f'\n{ce('trophy')} *المالك:*')
            for a in owners:
                lines.append(f'{ce('bolt')} {esc(a.user.first_name)}')
        if mods:
            lines.append(f'\n{ce('medal')} *المشرفون \\({len(mods)}\\):*')
            for i, a in enumerate(mods, 1):
                lines.append(f'{ce('eyes')} *{i}\\-* {esc(a.user.first_name)}')
        if bots_a:
            lines.append(f'\n{ce('robot')} *البوتات \\({len(bots_a)}\\):*')
            for b in bots_a:
                uname = f'@{b.user.username}' if b.user.username else esc(b.user.first_name)
                lines.append(f'{ce('bolt')} {esc(uname)}')
        lines.append(f'\n{SEP}')
        reply_rich_text(msg, '\n'.join(lines), parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} خطأ: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'البوتات')
def cmd_bots(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not is_group(msg):
        reply_rich_text(msg, f'{ce('ban_on')} يعمل داخل المجموعات فقط\\.', parse_mode='MarkdownV2')
        return
    try:
        admins = bot.get_chat_administrators(msg.chat.id)
        bot_admins = [a.user for a in admins if a.user.is_bot]
        if not bot_admins:
            reply_rich_text(msg, f'{ce('robot')} *قائمة البوتات المشرفة:*\n\n{ce('warn')} لا توجد بوتات مشرفة في هذه المجموعة\\.', parse_mode='MarkdownV2')
            return
        lines = [f'{ce('robot')} *「 قائمة البوتات المشرفة 」*', f'{SEP}', '']
        for i, b in enumerate(bot_admins, 1):
            uname = f'@{b.username}' if b.username else esc(b.first_name)
            lines.append(f'{ce('bolt')} *{i}\\-* {esc(uname)}')
        lines.append(f'\n{SEP}')
        lines.append(f'{ce('graph')} *الإجمالي:* {len(bot_admins)} بوت')
        reply_rich_text(msg, '\n'.join(lines), parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} خطأ: `{esc(str(e))}`', parse_mode='MarkdownV2')
warnings_db = {}

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'تحذير')
def cmd_warn(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    key = (msg.chat.id, t.id)
    warnings_db[key] = warnings_db.get(key, 0) + 1
    count = warnings_db[key]
    reply_rich_text(msg, f'{ce('warn')} تم تحذير *{esc(t.first_name)}*\\.\n{ce('graph')} التحذيرات: *{count}* من 3', parse_mode='MarkdownV2')
    if count >= 3:
        try:
            mute_until = int(time.time()) + 86400
            bot.restrict_chat_member(msg.chat.id, t.id, can_send_messages=False, until_date=mute_until)
            _add_group_record('muted_log', msg.chat.id, t.id, t.first_name)
            send_rich_text(msg.chat.id, f'{ce('mute_on')} تم كتم *{esc(t.first_name)}* تلقائياً *يوم كامل* بعد 3 تحذيرات\\.', parse_mode='MarkdownV2')
            warnings_db[key] = 0
        except Exception:
            pass

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'التحذيرات')
def cmd_check_warns(msg):
    if not is_group(msg):
        return
    t = require_target(msg)
    if not t:
        return
    count = warnings_db.get((msg.chat.id, t.id), 0)
    reply_rich_text(msg, f'{ce('warn')} تحذيرات *{esc(t.first_name)}*: *{count}* من 3', parse_mode='MarkdownV2')
BOT_CALL_OPENERS = ['قول ايه؟', 'عايز ايه يا صاحبي؟', 'شايفني دمج ولا ايه؟', 'انا بكيفك ولا ايه؟', 'لو مش عاجبك تعالى على بتاع ميدو هيكيفك؟', 'شد في زبو', 'قولها بسرعة يعني', 'امرك يا كبير', 'اتفضل، سامعك', 'قول اللي في دماغك من غير خجل', 'ايوه، تحت امرك', 'خير ان شاء الله؟', 'متلخبطش، اتكلم عادي', 'قول وانا سامعك', 'يا رب خير، اتفضل', 'معاك، اتكلم', 'ايوه يا وحش، قول', 'يلا بينا، اتكلم متلخبطش', 'حاضر يا فندم، امرك', 'قولها يا بطل من غير لف ودوران', 'خليها سريعة يعني، مستني', 'اه يا كبير، في ايه؟', 'زمبلك جاهز، اتكلم', 'اقولك ايه، سامعك بقالي شوية', 'يلا يا نجم، متتأخرش', 'قول اللي جواك وسيبك من الخجل', 'امرك من غيري يا وحش']
BOT_CALL_GOTCHA = ['خدتك عليه', 'قولتها لوحدك يا نجم 😂', 'مفيش هروب دلوقتي', 'شكلك وقعت في الفخ', 'متقولش محدش قالك', 'ده انت اللي طلبت كده', 'وقعت زي الفل', 'ولا حس ولا خبر ورا']
BOT_CALL_SPECIAL = {'opener': 'عارف ابو؟', 'gotcha': 'شد في زبو', 'requires': ('اه', 'اة', 'ايوه', 'ايوة')}
BOT_CALL_SPECIAL_WEIGHT = 1

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'بوت')
def cmd_bot_call(msg):
    if not is_group(msg):
        return
    mention = f'[{esc(msg.from_user.first_name)}](tg://user?id={msg.from_user.id})'
    if random.randint(1, len(BOT_CALL_OPENERS) + BOT_CALL_SPECIAL_WEIGHT) <= BOT_CALL_SPECIAL_WEIGHT:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        opener = esc(BOT_CALL_SPECIAL['opener'])
        gotcha = BOT_CALL_SPECIAL['gotcha']
        requires = BOT_CALL_SPECIAL['requires']
    else:
        opener = esc(random.choice(BOT_CALL_OPENERS))
        gotcha = random.choice(BOT_CALL_GOTCHA)
        requires = None
    sent = reply_rich_text(msg, f'*{mention} {opener}*', parse_mode='MarkdownV2')
    bot.register_next_step_handler(sent, _bot_call_gotcha, caller_id=msg.from_user.id, gotcha=gotcha, requires=requires)

def _bot_call_gotcha(msg, caller_id, gotcha, requires):
    try:
        if not msg.from_user or msg.from_user.id != caller_id:
            return
        if requires and (not msg.text or msg.text.strip() not in requires):
            return
        mention = f'[{esc(msg.from_user.first_name)}](tg://user?id={msg.from_user.id})'
        reply_rich_text(msg, f'*{mention} {esc(gotcha)}\\!*', parse_mode='MarkdownV2')
    except Exception as e:
        log_err('_bot_call_gotcha', e)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('ترحيب', 'رساله الترحيب', 'رسالة الترحيب'))
def cmd_welcome_preview(msg):
    if not is_group(msg):
        reply_rich_text(msg, f'{ce('ban_on')} يعمل داخل المجموعات فقط\\.', parse_mode='MarkdownV2')
        return
    mk = types.InlineKeyboardMarkup()
    txt = f'{ce('party')} اهلاً بك عزيزي في مجموعتنا\\!\n{ce('sparkles')} نتمنى لك وقتاً ممتعاً معنا\\.'
    try:
        if WELCOME_IMAGE_URL:
            send_rich_media_photo(msg.chat.id, _resolve_photo_source(WELCOME_IMAGE_URL), caption=txt, reply_markup=mk, parse_mode='MarkdownV2', reply_to_message_id=msg.message_id)
        else:
            send_rich_text(msg.chat.id, txt, reply_markup=mk, parse_mode='MarkdownV2', reply_to_message_id=msg.message_id)
    except Exception as e:
        log_err('cmd_welcome_preview', e)
        reply_rich_text(msg, txt, reply_markup=mk, parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الساعه', 'الساعة', 'ساعه', 'ساعة', 'الوقت'))
def cmd_time(msg):
    now = datetime.now(EGYPT_TZ)
    time_str = now.strftime('%I:%M:%S %p')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    reply_rich_text(msg, f'{SEP}\n{ce('lightning')} *الوقت الحالي* \\(توقيت مصر\\)\n\n`{esc(time_str)}`\n{SEP}', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('التاريخ', 'تاريخ'))
def cmd_date(msg):
    now = datetime.now(EGYPT_TZ)
    days_ar = ['الاثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد']
    months_ar = ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو', 'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر']
    day_name = days_ar[now.weekday()]
    month_name = months_ar[now.month - 1]
    date_str = f'{now.day} {month_name} {now.year}'
    reply_rich_text(msg, f'{SEP}\n{ce('lightning')} *التاريخ الحالي*\n\n*{esc(day_name)}* — `{esc(date_str)}`\n{SEP}', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('معلومات الجروب', 'معلومات المجموعة', 'الجروب', 'معلومات', 'المجموعه'))
def cmd_group_info(msg):
    if not is_group(msg):
        reply_rich_text(msg, f'{ce('ban_on')} يعمل داخل المجموعات فقط\\.', parse_mode='MarkdownV2')
        return
    try:
        chat = bot.get_chat(msg.chat.id)
        count = bot.get_chat_member_count(msg.chat.id)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        admins = bot.get_chat_administrators(msg.chat.id)
        bots_count = sum((1 for a in admins if a.user.is_bot))
        adm_count = len(admins) - bots_count
        title = esc(chat.title or '—')
        chat_id_s = esc(str(chat.id))
        username = esc('@' + chat.username) if chat.username else esc('خاصة')
        desc_raw = chat.description or 'لا يوجد وصف'
        desc = esc(desc_raw[:100] + '…' if len(desc_raw) > 100 else desc_raw)
        ctype = esc('سوبر جروب' if msg.chat.type == 'supergroup' else 'جروب عادي')
        reply_rich_text(msg, f'{SEP}\n{ce('globe2')} *معلومات المجموعة*\n\n{ce('pct100')} الاسم: *{title}*\n{ce('bolt')} اليوزر: {username}\n{ce('graph')} الآيدي: `{chat_id_s}`\n{ce('eyes')} الأعضاء: *{esc(str(count))}*\n{ce('medal')} المشرفين: *{esc(str(adm_count))}*\n{ce('robot')} البوتات: *{esc(str(bots_count))}*\n{ce('cogwheel')} النوع: {ctype}\n{ce('chat')} الوصف: _{desc}_\n{SEP}', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} خطأ: `{esc(str(e))}`', parse_mode='MarkdownV2')
group_rules = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'القوانين')
def cmd_rules(msg):
    if not is_group(msg):
        return
    rules = group_rules.get(msg.chat.id, 'لم يتم تعيين قوانين بعد\\.')
    reply_rich_text(msg, f'{SEP}\n{ce('warn2')} *قوانين المجموعة*\n\n{rules}\n{SEP}', parse_mode='MarkdownV2')

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('تعيين القوانين '))
def cmd_set_rules(msg):
    if not require_group_admin(msg):
        return
    rules_text = msg.text.strip()[len('تعيين القوانين '):].strip()
    group_rules[msg.chat.id] = esc(rules_text)
    reply_rich_text(msg, f'{ce('check')} تم حفظ القوانين\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('اذاعه '))
def cmd_broadcast(msg):
    if not is_developer(msg.from_user.id):
        reply_rich_text(msg, f'{ce('ban_on')} للمطور فقط\\.', parse_mode='MarkdownV2')
        return
    text = msg.text.strip()[6:].strip()
    if not text:
        reply_rich_text(msg, f'{ce('warn')} اكتب النص بعد `اذاعه`\\.', parse_mode='MarkdownV2')
        return
    reply_rich_text(msg, f'{ce('check')} تم إرسال الإذاعة\\.', parse_mode='MarkdownV2')
number_games = {}

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'أرقام')
def game_numbers_start(msg):
    if not is_group(msg):
        return
    secret = random.randint(1, 100)
    number_games[msg.chat.id] = {'number': secret, 'tries': 0}
    reply_rich_text(msg, f'{SEP}\n{ce('gamepad')} *لعبة الأرقام*\n\n{ce('num3')} اخترت رقماً بين *1* و *100*\n{ce('chat')} خمّن الرقم الصح\\!\n{SEP}', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().lstrip('-').isdigit() and (m.chat.id in number_games))
def game_numbers_guess(msg):
    game = number_games.get(msg.chat.id)
    if not game:
        return
    try:
        guess = int(msg.text.strip())
    except ValueError:
        return
    game['tries'] += 1
    secret = game['number']
    if guess == secret:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        del number_games[msg.chat.id]
        reply_rich_text(msg, f'{ce('party')} *صح\\!* الرقم كان *{secret}*\n{ce('medal')} عدد المحاولات: *{game['tries']}*', parse_mode='MarkdownV2')
    elif guess < secret:
        reply_rich_text(msg, f'{ce('chart_up')} الرقم أكبر\\! حاول تاني\\.', parse_mode='MarkdownV2')
    else:
        reply_rich_text(msg, f'{ce('chart_dn')} الرقم أصغر\\! حاول تاني\\.', parse_mode='MarkdownV2')
SENTENCES = [('الصبر مفتاح', 'الفرج'), ('من جدّ', 'وجد'), ('العقل السليم في الجسم', 'السليم'), ('الوقت كالسيف إن لم تقطعه', 'قطعك'), ('اليد الواحدة لا', 'تصفق')]
sentence_games = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'جمل')
def game_sentences(msg):
    if not is_group(msg):
        return
    q, a = random.choice(SENTENCES)
    sentence_games[msg.chat.id] = a
    reply_rich_text(msg, f'{SEP}\n{ce('chat')} *أكمل الجملة:*\n\n*{esc(q)} \\.\\.\\.* \n{SEP}', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.chat.id in sentence_games)
def game_sentences_answer(msg):
    answer = sentence_games.get(msg.chat.id)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not answer:
        return
    if msg.text.strip() == answer:
        del sentence_games[msg.chat.id]
        reply_rich_text(msg, f'{ce('party')} إجابة صح\\! {ce('medal')}', parse_mode='MarkdownV2')
WORDS_GAME = [('ما عاصمة مصر؟', 'القاهرة'), ('ما أكبر محيطات العالم؟', 'الهادي'), ('كم يوم في الأسبوع؟', '7'), ('ما لون السماء؟', 'ازرق'), ('كم ساعة في اليوم؟', '24')]
words_games = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'كلمات')
def game_words(msg):
    if not is_group(msg):
        return
    q, a = random.choice(WORDS_GAME)
    words_games[msg.chat.id] = a
    reply_rich_text(msg, f'{SEP}\n{ce('chat')} *سؤال:*\n\n*{esc(q)}*\n{SEP}', parse_mode='MarkdownV2')
CHALLENGES = ['اتصل بأول شخص في جهة الاتصال واقوله بحبك', 'غير صورة حسابك لمدة ساعة لحاجة محرجة', 'اكتب أسوأ نكتة تعرفها في المجموعة', 'ابعت اخر صورة في معرض صورك للمجموعة', 'غير اسمك في المجموعة لمدة ساعة لاسم غريب', 'قول 3 حاجات تحبها في حد في المجموعة']

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تحدي', 'تح'))
def game_challenge(msg):
    if not is_group(msg):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    reply_rich_text(msg, f'{SEP}\n{ce('target')} *تحدي عشوائي:*\n\n{esc(random.choice(CHALLENGES))}\n{SEP}', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('روليت', 'رو'))
def game_roulette(msg):
    if not is_group(msg):
        return
    roulette_pending[msg.chat.id] = {'msg_id': msg.message_id, 'starter': msg.from_user.id, 'participants': []}
    mk = types.InlineKeyboardMarkup()
    mk.row(types.InlineKeyboardButton(text='🎰 مشارك', callback_data=f'roulette_join_{msg.chat.id}', style='primary', icon_custom_emoji_id=CE['percent']))
    mk.row(types.InlineKeyboardButton(text='⚡ اختار الآن', callback_data=f'roulette_pick_{msg.chat.id}', style='danger', icon_custom_emoji_id=CE['lightning']))
    reply_rich_text(msg, f'{ce('pct')} *بدينا روليت\\!*\n\n{ce('wave')} الكل يسوي رياكشن على رسالتي ويبختار منكم واحد\n\n{ce('bolt')} عند الانتهاء اضغط *اختار الآن*', reply_markup=mk, parse_mode='MarkdownV2')
roulette_pending = {}

@bot.callback_query_handler(func=lambda c: c.data.startswith('roulette_join_'))
def cb_roulette_join(call):
    chat_id = int(call.data.split('_')[2])
    data = roulette_pending.get(chat_id)
    if not data:
        answer_callback_no_emoji(call.id, 'انتهت الروليت!', show_alert=True)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    uid = call.from_user.id
    name = call.from_user.first_name
    if uid not in [p['id'] for p in data['participants']]:
        data['participants'].append({'id': uid, 'name': name})
        answer_callback_no_emoji(call.id, f'✅ انضممت للروليت يا {name}!')
    else:
        answer_callback_no_emoji(call.id, 'انت اشتركت قبل كده!')

@bot.callback_query_handler(func=lambda c: c.data.startswith('roulette_pick_'))
def cb_roulette_pick(call):
    chat_id = int(call.data.split('_')[2])
    data = roulette_pending.get(chat_id)
    if not data:
        answer_callback_no_emoji(call.id, 'مفيش روليت!', show_alert=True)
        return
    if call.from_user.id != data['starter'] and (not is_chat_admin(chat_id, call.from_user.id)):
        answer_callback_no_emoji(call.id, 'بس اللي بدأ الروليت أو مشرف يقدر يختار!', show_alert=True)
        return
    parts = data['participants']
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not parts:
        answer_callback_no_emoji(call.id, 'محدش اشترك!', show_alert=True)
        return
    chosen = random.choice(parts)
    del roulette_pending[chat_id]
    safe_edit(chat_id, call.message.message_id, f'{ce('pct')} *الروليت اختار:*\n\n{ce('spark')} *{esc(chosen['name'])}* {ce('target')}', None)
WHEEL_PRIZES = ['🎁 جايزة كبيرة', '😂 جايزة وهمية', '🍀 حظ سعيد المرة الجاية', '⭐ نجمة مميزة', '🔥 جايزة نار', '💎 ماسة']

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('عجله الحظ', 'عجلة الحظ', 'عجله', 'عجلة', 'ع'))
def game_wheel(msg):
    if not is_group(msg):
        return
    reply_rich_text(msg, f'{ce('lightning')} *دورت العجلة\\.\\.\\. وطلعت:*\n\n{esc(random.choice(WHEEL_PRIZES))}', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('نرد', 'رمي نرد', 'ن'))
def game_dice(msg):
    if not is_group(msg):
        return
    n = random.randint(1, 6)
    faces = ['⚀', '⚁', '⚂', '⚃', '⚄', '⚅']
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    reply_rich_text(msg, f'{ce('target')} النرد طلع: {faces[n - 1]} \\({n}\\)', parse_mode='MarkdownV2')
xo_games = {}
XO_WIN_COMBOS = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

def _xo_check_winner(board):
    for a, b, c in XO_WIN_COMBOS:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None

def _xo_is_draw(board):
    return all(board) and (not _xo_check_winner(board))

def _xo_cell_label(v):
    return 'X' if v == 'x' else 'O' if v == 'o' else '—'

def _xo_build_markup(chat_id, board, active=True):
    mk = types.InlineKeyboardMarkup(row_width=3)
    for row in range(3):
        cells = []
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        for col in range(3):
            idx = row * 3 + col
            cb = f'xo_cell_{chat_id}_{idx}' if active else 'xo_noop'
            cells.append(types.InlineKeyboardButton(_xo_cell_label(board[idx]), callback_data=cb))
        mk.row(*cells)
    return mk

def _xo_status_text(game):
    x_name = esc(game['x_name'])
    if not game['o_id']:
        return f'{SEP}\n{ce('gamepad')} *لعبة إكس أو*\n\nX اللاعب الأول: *{x_name}*\n{ce('loading')} في انتظار لاعب ثاني للانضمام\\.\\.\\.\n{SEP}'
    o_name = esc(game['o_name'])
    turn_name = x_name if game['turn'] == 'x' else o_name
    turn_mark = 'X' if game['turn'] == 'x' else 'O'
    return f'{SEP}\n{ce('gamepad')} *لعبة إكس أو*\n\nX *{x_name}*  ضد  O *{o_name}*\n\n{turn_mark} دور: *{turn_name}*\n{SEP}'

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('اكس او', 'اكس أو', 'إكس أو', 'او', 'xo', 'XO', 'تيك تاك تو'))
def game_xo_start(msg):
    if not is_group(msg):
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    chat_id = msg.chat.id
    if chat_id in xo_games:
        reply_rich_text(msg, f'{ce('warn')} *فيه لعبة إكس أو شغالة دلوقتي في المجموعة\\!*', parse_mode='MarkdownV2')
        return
    game = {'board': [''] * 9, 'x_id': msg.from_user.id, 'x_name': msg.from_user.first_name, 'o_id': None, 'o_name': None, 'turn': 'x', 'msg_id': None}
    xo_games[chat_id] = game
    mk = types.InlineKeyboardMarkup()
    mk.row(types.InlineKeyboardButton('🔗 انضم كخصم', callback_data=f'xo_join_{chat_id}'))
    mk.row(types.InlineKeyboardButton('🚫 إلغاء', callback_data=f'xo_cancel_{chat_id}'))
    sent = reply_rich_text(msg, _xo_status_text(game), reply_markup=mk, parse_mode='MarkdownV2')
    game['msg_id'] = sent.message_id

@bot.callback_query_handler(func=lambda c: c.data.startswith('xo_join_'))
def cb_xo_join(call):
    chat_id = int(call.data.split('_', 2)[2])
    game = xo_games.get(chat_id)
    if not game or game.get('o_id'):
        answer_callback_no_emoji(call.id, 'مفيش لعبة إكس أو منتظرة لاعب دلوقتي!', show_alert=True)
        return
    if call.from_user.id == game['x_id']:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        answer_callback_no_emoji(call.id, 'لازم حد تاني ينضم، مش انت!', show_alert=True)
        return
    game['o_id'] = call.from_user.id
    game['o_name'] = call.from_user.first_name
    mk = _xo_build_markup(chat_id, game['board'])
    try:
        edit_rich_text(_xo_status_text(game), chat_id, game['msg_id'], reply_markup=mk, parse_mode='MarkdownV2')
    except Exception as e:
        log_err('xo_join_edit', e)
    answer_callback_no_emoji(call.id, 'انضممت للعبة! دور X يبدأ.')

@bot.callback_query_handler(func=lambda c: c.data.startswith('xo_cancel_'))
def cb_xo_cancel(call):
    chat_id = int(call.data.split('_', 2)[2])
    game = xo_games.get(chat_id)
    if not game:
        answer_callback_no_emoji(call.id, 'مفيش لعبة!', show_alert=True)
        return
    if call.from_user.id != game['x_id'] and (not is_chat_admin(chat_id, call.from_user.id)):
        answer_callback_no_emoji(call.id, 'بس اللي بدأ اللعبة أو مشرف يقدر يلغيها!', show_alert=True)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    xo_games.pop(chat_id, None)
    try:
        bot.delete_message(chat_id, game['msg_id'])
    except Exception:
        pass
    answer_callback_no_emoji(call.id, 'تم إلغاء اللعبة.')

@bot.callback_query_handler(func=lambda c: c.data == 'xo_noop')
def cb_xo_noop(call):
    answer_callback_no_emoji(call.id)

@bot.callback_query_handler(func=lambda c: c.data.startswith('xo_cell_'))
def cb_xo_cell(call):
    parts = call.data.split('_')
    chat_id = int(parts[2])
    idx = int(parts[3])
    game = xo_games.get(chat_id)
    if not game or not game.get('o_id'):
        answer_callback_no_emoji(call.id, 'اللعبة لسه مبدأتش أو خلصت!', show_alert=True)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    uid = call.from_user.id
    if uid not in (game['x_id'], game['o_id']):
        answer_callback_no_emoji(call.id, 'انت مش لاعب في اللعبة دي!', show_alert=True)
        return
    expected_id = game['x_id'] if game['turn'] == 'x' else game['o_id']
    if uid != expected_id:
        answer_callback_no_emoji(call.id, 'مش دورك دلوقتي!', show_alert=True)
        return
    if game['board'][idx]:
        answer_callback_no_emoji(call.id, 'الخانة دي متاخده!', show_alert=True)
        return
    game['board'][idx] = game['turn']
    winner = _xo_check_winner(game['board'])
    draw = not winner and _xo_is_draw(game['board'])
    if winner or draw:
        mk = _xo_build_markup(chat_id, game['board'], active=False)
        if winner:
            win_name = game['x_name'] if winner == 'x' else game['o_name']
            win_mark = 'X' if winner == 'x' else 'O'
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            result_text = f'{SEP}\n{ce('trophy')} *{win_mark} {esc(win_name)} كسب اللعبة\\!*\n{SEP}'
        else:
            result_text = f'{SEP}\n{ce('handshake')} *تعادل\\! محدش كسب\\.*\n{SEP}'
        msg_id = game['msg_id']
        try:
            edit_rich_text(result_text, chat_id, msg_id, reply_markup=mk, parse_mode='MarkdownV2')
        except Exception as e:
            log_err('xo_result_edit', e)
        answer_callback_no_emoji(call.id)
        xo_games.pop(chat_id, None)

        def _cleanup(cid=chat_id, mid=msg_id):
            time.sleep(5)
            try:
                bot.delete_message(cid, mid)
            except Exception:
                pass
        threading.Thread(target=_cleanup, daemon=True).start()
        return
    game['turn'] = 'o' if game['turn'] == 'x' else 'x'
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    mk = _xo_build_markup(chat_id, game['board'])
    try:
        edit_rich_text(_xo_status_text(game), chat_id, game['msg_id'], reply_markup=mk, parse_mode='MarkdownV2')
    except Exception as e:
        log_err('xo_move_edit', e)
    answer_callback_no_emoji(call.id)

@bot.message_handler(func=lambda m: m.text and m.chat.id in words_games)
def game_words_answer(msg):
    answer = words_games.get(msg.chat.id)
    if not answer:
        return
    if msg.text.strip().lower() in answer.lower():
        del words_games[msg.chat.id]
        reply_rich_text(msg, f'{ce('party')} إجابة صح\\! {ce('medal')}', parse_mode='MarkdownV2')
content_locks = {}
flood_tracker = {}
LOCK_NAMES = {'links': ['الروابط', 'روابط'], 'photos': ['الصور', 'صور'], 'videos': ['الفيديوهات', 'فيديوهات'], 'documents': ['الملفات', 'ملفات'], 'stickers': ['الملصقات', 'ملصقات'], 'animations': ['الجيف', 'جيف'], 'forwards': ['التوجيه', 'توجيه'], 'inline': ['الانلاين', 'انلاين'], 'edit': ['التعديل', 'تعديل'], 'flood': ['التكرار', 'السبام'], 'bigmsg': ['الرسائل الطويلة']}
NAME_TO_KEY = {name: key for key, names in LOCK_NAMES.items() for name in names}
LOCK_EMOJI = {'links': ('🔗', 'lock2'), 'photos': ('🖼️', 'ribbon'), 'videos': ('🎬', 'play_btn'), 'documents': ('📁', 'tape'), 'stickers': ('🎟️', 'ribbon'), 'animations': ('🎞️', 'tape'), 'forwards': ('↪️', 'arrow_r'), 'inline': ('🤖', 'robot'), 'edit': ('✏️', 'feather'), 'flood': ('⚡', 'lightning'), 'bigmsg': ('📝', 'feather')}
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
URL_RE = re.compile('(https?://|t\\.me/|www\\.)', re.I)

def is_lock_toggle(m):
    if not (m.text and is_group(m)):
        return False
    t = m.text.strip()
    if not (t.startswith('قفل ') or t.startswith('فتح ')):
        return False
    parts = t.split(' ', 1)
    name = parts[1].strip() if len(parts) > 1 else ''
    return name in NAME_TO_KEY or name == 'الكل'

@bot.message_handler(func=is_lock_toggle)
def cmd_toggle_lock(msg):
    if not require_group_admin(msg):
        return
    t = msg.text.strip()
    action, name = t.split(' ', 1)
    name = name.strip()
    locks = content_locks.setdefault(msg.chat.id, set())
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if name == 'الكل':
        if action == 'قفل':
            locks.update(LOCK_NAMES.keys())
            reply_rich_text(msg, f'{ce('lock')} تم قفل كل المحتويات\\.', parse_mode='MarkdownV2')
        else:
            locks.clear()
            reply_rich_text(msg, f'{ce('lock2')} تم فتح كل المحتويات\\.', parse_mode='MarkdownV2')
        return
    key = NAME_TO_KEY[name]
    ec, ek = LOCK_EMOJI.get(key, ('🔒', 'lock'))
    if action == 'قفل':
        locks.add(key)
        reply_rich_text(msg, f'{ce(ec, ek)} تم قفل *{esc(name)}*\\.', parse_mode='MarkdownV2')
    else:
        locks.discard(key)
        reply_rich_text(msg, f'{ce(ec, ek)} تم فتح *{esc(name)}*\\.', parse_mode='MarkdownV2')

def lock_violation_type(m):
    locks = content_locks.get(m.chat.id)
    if not locks:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return None
    if 'forwards' in locks and getattr(m, 'forward_date', None):
        return 'forwards'
    if 'inline' in locks and getattr(m, 'via_bot', None):
        return 'inline'
    if 'links' in locks and m.text and URL_RE.search(m.text):
        return 'links'
    if 'bigmsg' in locks and m.text and (len(m.text) > 400):
        return 'bigmsg'
    if 'photos' in locks and m.photo:
        return 'photos'
    if 'videos' in locks and m.video:
        return 'videos'
    if 'documents' in locks and m.document:
        return 'documents'
    if 'stickers' in locks and m.sticker:
        return 'stickers'
    if 'animations' in locks and m.animation:
        return 'animations'
    return None

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def lock_filter(m):
    if not is_group(m):
        return False
    if m.from_user and is_chat_admin(m.chat.id, m.from_user.id):
        return False
    return lock_violation_type(m) is not None

@bot.message_handler(func=lock_filter, content_types=['text', 'photo', 'video', 'document', 'sticker', 'animation'])
def cmd_lock_delete(msg):
    vtype = lock_violation_type(msg)
    ec, ek = LOCK_EMOJI.get(vtype, ('🔒', 'lock'))
    try:
        bot.delete_message(msg.chat.id, msg.message_id)
        send_rich_text(msg.chat.id, f'{ce(ec, ek)} تم حذف رسالة من *{esc(msg.from_user.first_name)}* — هذا النوع من المحتوى مقفول\\.', parse_mode='MarkdownV2')
    except Exception as e:
        log_err('lock delete', e)

@bot.edited_message_handler(content_types=['text'])
def on_message_edited(msg):
    if not is_group(msg):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    if 'edit' not in content_locks.get(msg.chat.id, set()):
        return
    if msg.from_user and is_chat_admin(msg.chat.id, msg.from_user.id):
        return
    try:
        bot.delete_message(msg.chat.id, msg.message_id)
    except Exception as e:
        log_err('on_message_edited', e)

def flood_filter(m):
    if not is_group(m):
        return False
    if 'flood' not in content_locks.get(m.chat.id, set()):
        return False
    if not m.from_user or is_chat_admin(m.chat.id, m.from_user.id):
        return False
    key = (m.chat.id, m.from_user.id)
    now = time.time()
    arr = flood_tracker.setdefault(key, [])
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    arr.append(now)
    if len(arr) > 5:
        arr.pop(0)
    return len(arr) >= 5 and arr[-1] - arr[0] <= 4

@bot.message_handler(func=flood_filter, content_types=['text', 'photo', 'video', 'document', 'sticker', 'animation'])
def cmd_flood_action(msg):
    try:
        bot.restrict_chat_member(msg.chat.id, msg.from_user.id, can_send_messages=False)
        reply_rich_text(msg, f'{ce('mute_on')} تم كتم *{esc(msg.from_user.first_name)}* بسبب إرسال رسائل سريعة ومتكررة \\(سبام\\)\\.', parse_mode='MarkdownV2')
        flood_tracker[msg.chat.id, msg.from_user.id] = []
    except Exception as e:
        log_err('flood action', e)
SWEAR_WORDS = ['كسمك', 'كسم', 'كس', 'زبي', 'زب', 'زبك', 'خول', 'خوله', 'احا', 'اح', 'متناك', 'متناكة', 'عرص', 'عرصه', 'شرموط', 'شرموطه', 'نيك', 'بنيك', 'هنيك', 'اتناك', 'منيك', 'منيوك', 'وسخ', 'وسخه', 'قحبة', 'قحبه', 'قحب', 'عاهرة', 'عاهره', 'بظر', 'فرخه', 'فرخ', 'طيز', 'طيزك', 'طيزه', 'ابن الزنا', 'ابن المتناكة', 'يلعن ابوك', 'يلعن دينك', 'لعن ابوك', 'لعن دينك', 'ابن الشرموطة', 'ابن الكلب', 'بنت الكلب', 'لقيط', 'لقيطة', 'زاني', 'زانية', 'ديوث', 'قواد', 'يلعن امك', 'لعن امك', 'سافل', 'سافله', 'نذل', 'نذله', 'وقح', 'وقحة']
swear_filter_groups = {}

def has_swear(text):
    if not text:
        return False
    t = text.lower()
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return any((w in t for w in SWEAR_WORDS))
SWEAR_EMOJI_CYCLE = [('⛔', 'mute_on'), ('🚫', 'ban_on'), ('❗', 'warn'), ('‼️', 'warn2'), ('⚠️', 'triangle'), ('🔺', 'triangle2'), ('💥', 'kick'), ('🔒', 'shield'), ('🔥', 'fire'), ('❌', 'redx')]
_swear_counter = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('منع السب', 'تفعيل منع السب'))
def enable_swear(msg):
    if not require_group_admin(msg):
        return
    swear_filter_groups[msg.chat.id] = True
    reply_rich_text(msg, f'{ce('shield')} تم تفعيل فلتر السب\\.\n{ce('triangle')} من يسب سيُكتم تلقائياً\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الغاء منع السب', 'إلغاء منع السب', 'تعطيل منع السب'))
def disable_swear(msg):
    if not require_group_admin(msg):
        return
    swear_filter_groups[msg.chat.id] = False
    reply_rich_text(msg, f'{ce('mute_off')} تم إلغاء فلتر السب\\.', parse_mode='MarkdownV2')
JOKES = ['ليه السمكة مارضيتش تلعب كوتشينة؟ عشان كانت خايفة من الشبكة\\!', 'واحد سأل صاحبه: بتعمل ايه؟ قاله: بفكر\\. قاله: ولا حاجة يبقى\\.', 'ابني بقالك حاجة في الكلية؟ لا، الكلية بقالها حاجة فيا\\.', 'ليه الكمبيوتر راح الدكتور؟ عشان كان عنده فيرس\\.', 'واحد قال لصاحبه: عملت دايت؟ قاله: ايه، بطلت أعد السعرات وبدأت أعد الفلوس\\.']
QUOTES = ['النجاح هو نتيجة التحضير الجيد والعمل الجاد والتعلم من الفشل\\.', 'لا تنتظر الفرصة، اصنعها بنفسك\\.', 'أصعب الأوقات غالباً تسبق أعظم اللحظات\\.', 'ثق بنفسك أكثر مما تثق بمخاوفك\\.', 'الوقت الذي تستمتع فيه وهو ضائع، ليس ضائعاً\\.']

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('نكتة', 'نكته', 'قول نكتة'))
def cmd_joke(msg):
    j = random.choice(JOKES)
    reply_rich_text(msg, f'{ce('smile')} {j}', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('اقتباس', 'حكمة', 'اقتباس اليوم'))
def cmd_quote(msg):
    q = random.choice(QUOTES)
    reply_rich_text(msg, f'{ce('diamond')} _{q}_', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('رمي عملة', 'عملة'))
def cmd_coinflip(msg):
    result = random.choice(['صورة 🪙', 'كتابة 🪙'])
    reply_rich_text(msg, f'{ce('target')} النتيجة: *{esc(result)}*', parse_mode='MarkdownV2')
welcome_settings = {}
goodbye_settings = {}
_waiting_welcome = {}
DEFAULT_WELCOME = f'<b>{{منشن}}\n\n≡ ———— {{المجموعه}} ———— ≡\n\n<blockquote>أهلاً بيك يا {{الاسم}} {hce('party')}\nنورتنا وتمنالك وقت حلو معانا</blockquote>\n<blockquote>تاريخ انضمامك {hce('history')}\n{{التاريخ}}</blockquote>\n<blockquote>الساعة {hce('pack_alarm')}\n{{الوقت}}</blockquote></b>'
DEFAULT_GOODBYE = 'وداعاً يا {الاسم} 👋\nنورت {المجموعه} وفي امان الله'

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _get_group_invite_link(chat):
    """بيجيب رابط دعوة المجموعة: يوزرنيم عام لو موجود، وإلا بيحاول يصدّر رابط دعوة (البوت لازم يكون أدمن بصلاحية الدعوة)."""
    try:
        if getattr(chat, 'username', None):
            return f'https://t.me/{chat.username}'
        if getattr(chat, 'invite_link', None):
            return chat.invite_link
        return bot.export_chat_invite_link(chat.id)
    except Exception as e:
        log_err('_get_group_invite_link', e)
        return None

def build_welcome_buttons(user, chat):
    """أزرار رسالة الترحيب: زرار يودي لبروفايل العضو الجديد، وتحته زرار رابط المجموعة."""
    mk = types.InlineKeyboardMarkup(row_width=1)
    mk.row(pbtn(f'ملف {user.first_name or 'العضو'}', 'eyes', url=f'tg://user?id={user.id}'))
    invite_link = _get_group_invite_link(chat)
    if invite_link:
        mk.row(gbtn('رابط المجموعة', 'link2', url=invite_link))
    return mk

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def fill_placeholders(text, user, chat):
    """بيستبدل المتغيرات جوه نص الترحيب/الوداع. الناتج معمول عشان يتبعت
    بـ parse_mode=HTML، فالقيم المتغيرة (اسم/يوزر/اسم جروب) بتتعمل لها
    esc_html عشان ميحصلش كسر في الـ HTML، أما نص الأدمن نفسه (بما فيه أي
    تاجات HTML كتبها زي <b> أو <i>) بيفضل زي ما هو من غير أي تعديل أو بولد إجباري،
    عشان الأدمن يقدر يرتب شكل الرسالة على مزاجه بالكامل."""
    name = user.first_name if user else 'صديقنا'
    uid = str(user.id) if user else ''
    uname = '@' + user.username if user and user.username else 'بدون يوزر'
    mention_raw = f'<a href="tg://user?id={user.id}">{esc_html(name)}</a>' if user else esc_html(name)
    now = datetime.now(EGYPT_TZ)
    rules = group_rules.get(chat.id, 'لم يتم تعيين قوانين بعد')
    group_name = chat.title or 'المجموعة'
    out = text
    out = out.replace('{الاسم}', esc_html(name))
    out = out.replace('{الايدي}', esc_html(uid))
    out = out.replace('{يوزر}', esc_html(uname))
    out = out.replace('{اليوزر}', esc_html(uname))
    out = out.replace('{المجموعه}', esc_html(group_name))
    out = out.replace('{القوانين}', esc_html(rules))
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    out = out.replace('{التاريخ}', now.strftime('%Y-%m-%d'))
    out = out.replace('{الوقت}', now.strftime('%I:%M %p'))
    out = out.replace('{name}', esc_html(name))
    out = out.replace('{group}', esc_html(group_name))
    out = out.replace('{منشن}', mention_raw)
    return out
WELCOME_PLACEHOLDERS_GUIDE = f'<blockquote>{ce('eyes')} <b>بيانات العضو</b>\n• <b>{{الاسم}}</b> — اسم المستخدم\n• <b>{{الايدي}}</b> — آيدي المستخدم\n• <b>{{يوزر}}</b> — يوزر المستخدم\n• <b>{{منشن}}</b> — منشن (تاج) المستخدم\n\n{ce('globe2')} <b>بيانات المجموعة</b>\n• <b>{{المجموعه}}</b> — اسم المجموعة\n• <b>{{القوانين}}</b> — قوانين المجموعة\n\n🕒 <b>الوقت والتاريخ</b>\n• <b>{{الوقت}}</b> — الوقت الحالي\n• <b>{{التاريخ}}</b> — تاريخ اليوم</blockquote>'
_waiting_goodbye = {}

@bot.message_handler(func=lambda m: m.text and (m.text.strip() == 'تعيين ترحيب' or m.text.strip() == 'تعيين رسالة الترحيب'))
def cmd_set_welcome_guide(msg):
    """تعيين ترحيب أو تعيين رسالة الترحيب — نفس الأمر، يطلب النص (أو صورة مع كابشن) في رسالة تالية"""
    if not require_group_admin(msg):
        return
    _waiting_welcome[msg.chat.id] = msg.from_user.id
    reply_rich_text(msg, f'{ce('party')} <b>أرسل رسالة الترحيب اللي عايزها</b>\n{ce('ribbon')} نص عادي، أو صورة والرسالة كابشن ليها\n\n{WELCOME_PLACEHOLDERS_GUIDE}\n\n{ce('bulb')} بتدعم HTML كامل (بولد &lt;b&gt;، مائل &lt;i&gt;) وإيموجي مميزة (<code>&lt;tg-emoji emoji-id="ID"&gt;😀&lt;/tg-emoji&gt;</code>)\n{ce('bulb')} <b>مثال:</b> {{منشن}} أهلاً بيك في <b>{{المجموعه}}</b> 🎉', parse_mode='HTML')

@bot.message_handler(content_types=['text', 'photo'], func=lambda m: is_group(m) and m.chat.id in _waiting_welcome and (m.from_user.id == _waiting_welcome.get(m.chat.id)))
def cmd_receive_welcome_text(msg):
    """استقبال رسالة الترحيب (نص أو صورة+كابشن) بعد الأمر تعيين ترحيب"""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    new_text = (msg.text or msg.caption or '').strip()
    if not new_text and (not msg.photo):
        return
    _waiting_welcome.pop(msg.chat.id, None)
    settings = welcome_settings.setdefault(msg.chat.id, {'enabled': True, 'photo': None})
    if new_text:
        settings['text'] = new_text
    if msg.photo:
        settings['photo'] = msg.photo[-1].file_id
    settings['enabled'] = True
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('check')} <b>تم حفظ رسالة الترحيب!</b> {ce('party')}\n\n{ce('bulb')} هتظهر للأعضاء الجداد على طول.', parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('تعيين صورة الترحيب'))
def cmd_set_welcome_photo(msg):
    if not require_group_admin(msg):
        return
    if not (msg.reply_to_message and msg.reply_to_message.photo):
        reply_rich_text(msg, f'{ce('triangle')} لازم ترد على صورة بالأمر ده.', parse_mode='HTML')
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    settings = welcome_settings.setdefault(msg.chat.id, {'enabled': True, 'text': None})
    settings['photo'] = msg.reply_to_message.photo[-1].file_id
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('check')} تم حفظ صورة الترحيب.', parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الغاء الترحيب', 'تعطيل الترحيب'))
def cmd_disable_welcome(msg):
    if not require_group_admin(msg):
        return
    welcome_settings.setdefault(msg.chat.id, {})['enabled'] = False
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('ban_on')} تم إيقاف رسالة الترحيب.', parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تفعيل الترحيب',))
def cmd_enable_welcome(msg):
    if not require_group_admin(msg):
        return
    s = welcome_settings.setdefault(msg.chat.id, {})
    s['enabled'] = True
    _persist_group_feature_settings()
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not s.get('text'):
        _waiting_welcome[msg.chat.id] = msg.from_user.id
        reply_rich_text(msg, f'{ce('check')} <b>تم تفعيل الترحيب!</b>\n\n{ce('party')} <b>أرسل رسالة الترحيب الآن</b> (نص أو صورة بكابشن):\n\n{WELCOME_PLACEHOLDERS_GUIDE}\n{ce('bulb')} <b>مثال:</b> أهلاً {{منشن}} في {{المجموعه}} 🎉', parse_mode='HTML')
    else:
        reply_rich_text(msg, f'{ce('check')} <b>تم تفعيل رسالة الترحيب!</b>', parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text and (m.text.strip() == 'تعيين وداع' or m.text.strip() == 'تعيين رسالة الوداع'))
def cmd_set_goodbye_guide(msg):
    """تعيين وداع أو تعيين رسالة الوداع — يطلب النص (أو صورة مع كابشن) في رسالة تالية"""
    if not require_group_admin(msg):
        return
    _waiting_goodbye[msg.chat.id] = msg.from_user.id
    reply_rich_text(msg, f'{ce('wave')} <b>أرسل رسالة الوداع اللي عايزها</b>\n{ce('ribbon')} تقدر تبعتها كنص عادي، أو تبعت صورة وتكتب الرسالة كابشن ليها\n\n{ce('bulb')} <b>المتغيرات المتاحة:</b>\n\n{WELCOME_PLACEHOLDERS_GUIDE}\n{ce('bulb')} الرسالة بتدعم HTML، فرتّبها زي ما يعجبك\n{ce('bulb')} <b>مثال:</b> وداعاً يا {{الاسم}} 👋', parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('تعيين رسالة الوداع '))
def cmd_set_goodbye(msg):
    if not require_group_admin(msg):
        return
    new_text = msg.text.strip()[len('تعيين رسالة الوداع '):].strip()
    if not new_text:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        reply_rich_text(msg, f'{ce('triangle')} اكتب النص بعد الأمر.', parse_mode='HTML')
        return
    settings = goodbye_settings.setdefault(msg.chat.id, {'photo': None})
    settings['text'] = new_text
    settings['enabled'] = True
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('check')} تم حفظ رسالة الوداع الجديدة.', parse_mode='HTML')

@bot.message_handler(content_types=['text', 'photo'], func=lambda m: is_group(m) and m.chat.id in _waiting_goodbye and (m.from_user.id == _waiting_goodbye.get(m.chat.id)))
def cmd_receive_goodbye_text(msg):
    """استقبال رسالة الوداع (نص أو صورة+كابشن) بعد الأمر تعيين وداع"""
    new_text = (msg.text or msg.caption or '').strip()
    if not new_text and (not msg.photo):
        return
    _waiting_goodbye.pop(msg.chat.id, None)
    settings = goodbye_settings.setdefault(msg.chat.id, {'enabled': True, 'photo': None})
    if new_text:
        settings['text'] = new_text
    if msg.photo:
        settings['photo'] = msg.photo[-1].file_id
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    settings['enabled'] = True
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('check')} <b>تم حفظ رسالة الوداع!</b> {ce('wave')}', parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('تعيين صورة الوداع'))
def cmd_set_goodbye_photo(msg):
    if not require_group_admin(msg):
        return
    if not (msg.reply_to_message and msg.reply_to_message.photo):
        reply_rich_text(msg, f'{ce('triangle')} لازم ترد على صورة بالأمر ده.', parse_mode='HTML')
        return
    settings = goodbye_settings.setdefault(msg.chat.id, {'enabled': True, 'text': None})
    settings['photo'] = msg.reply_to_message.photo[-1].file_id
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('check')} تم حفظ صورة الوداع.', parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الغاء الوداع', 'تعطيل الوداع'))
def cmd_disable_goodbye(msg):
    if not require_group_admin(msg):
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    goodbye_settings.setdefault(msg.chat.id, {})['enabled'] = False
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('ban_on')} تم إيقاف رسالة الوداع.', parse_mode='HTML')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'تفعيل الوداع')
def cmd_enable_goodbye(msg):
    if not require_group_admin(msg):
        return
    goodbye_settings.setdefault(msg.chat.id, {})['enabled'] = True
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('check')} تم تفعيل رسالة الوداع.', parse_mode='HTML')

@bot.message_handler(content_types=['new_chat_members'])
def on_new_member(msg):
    me_id = bot.get_me().id
    if any((u.id == me_id for u in msg.new_chat_members)):
        if msg.chat.id in load_admin_data().get('banned_groups', []):
            try:
                bot.leave_chat(msg.chat.id)
            except Exception:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                pass
            return
    guard_check(msg)
    settings = welcome_settings.get(msg.chat.id, {})
    if settings.get('enabled', True) is False:
        return
    for user in msg.new_chat_members:
        if user.is_bot and user.id == bot.get_me().id:
            continue
        if captcha_settings.get(msg.chat.id, False) and (not user.is_bot):
            start_captcha_for(msg.chat.id, user)
        custom_text = settings.get('text') or DEFAULT_WELCOME
        photo = settings.get('photo')
        txt = fill_placeholders(custom_text, user, msg.chat)
        kb = build_welcome_buttons(user, msg.chat)
        try:
            if photo:
                send_rich_media_photo(msg.chat.id, photo, caption=txt or None, parse_mode='HTML', reply_markup=kb)
            else:
                send_rich_text(msg.chat.id, txt, parse_mode='HTML', reply_markup=kb)
        except Exception as e:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            log_err('on_new_member', e)
            try:
                if txt:
                    send_rich_text(msg.chat.id, txt, parse_mode='HTML', reply_markup=kb)
            except Exception:
                pass

@bot.message_handler(content_types=['left_chat_member'])
def on_member_left(msg):
    settings = goodbye_settings.get(msg.chat.id, {})
    if not settings.get('enabled', False):
        return
    user = msg.left_chat_member
    if user and user.is_bot and (user.id == bot.get_me().id):
        return
    raw_text = settings.get('text') or DEFAULT_GOODBYE
    txt = f'{ce('wave')} {fill_placeholders(raw_text, user, msg.chat)}'
    photo = settings.get('photo')
    try:
        if photo:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            send_rich_media_photo(msg.chat.id, photo, caption=txt, parse_mode='HTML')
        else:
            send_rich_text(msg.chat.id, txt, parse_mode='HTML')
    except Exception as e:
        log_err('on_member_left', e)

@bot.message_handler(func=lambda m: m.text and m.text.strip() in '.')
def cmd_salah(msg):
    reply_rich_text(msg, f'{ce('heart_p')} *صلِّ على النبي* {ce('heart_p')}', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('صور', 'صوره', 'صورة'))
def cmd_random_photo(msg):
    try:
        seed = random.randint(1, 100000)
        photo_url = f'https://picsum.photos/seed/{seed}/900/650'
        cap = f'{ce('mic2')} *صورة عشوائية لك* {ce('sparkles')}'
        send_rich_media_photo(msg.chat.id, photo_url, caption=cap, parse_mode='MarkdownV2', reply_to_message_id=msg.message_id)
    except Exception as e:
        log_err('cmd_random_photo', e)
        reply_rich_text(msg, f'{ce('triangle')} مقدرتش أجيب صورة دلوقتي، جرب تاني\\.', parse_mode='MarkdownV2')
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
group_ranks = {}

def _persist_group_ranks(chat_id):
    """يحفظ رتب الجروب ده (بالأعضاء والصلاحيات) في admin_panel_data.json
    عشان تفضل موجودة بعد أي إعادة تشغيل للبوت."""

    def _upd(d):
        ranks = group_ranks.get(chat_id, {})
        serializable = {name: {'members': sorted(r.get('members', set())), 'perms': r.get('perms', {})} for name, r in ranks.items()}
        d.setdefault('group_ranks', {})[str(chat_id)] = serializable
    update_admin_data(_upd)

def load_group_ranks_on_startup():
    """يحمّل الرتب المخصصة المحفوظة (اضف رتبه) عند تشغيل البوت."""
    try:
        saved = load_admin_data().get('group_ranks', {})
        for chat_id_str, ranks in saved.items():
            try:
                chat_id = int(chat_id_str)
            except (TypeError, ValueError):
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                continue
            group_ranks[chat_id] = {name: {'members': set(r.get('members', [])), 'perms': r.get('perms', {})} for name, r in ranks.items()}
        if saved:
            logger.info(f'✅ تم تحميل الرتب المخصصة المحفوظة لـ {len(saved)} جروب')
    except Exception as ex:
        log_err('load_group_ranks_on_startup', ex)

def _rank_perm_markup(chat_id, rank_name):
    perms = group_ranks.get(chat_id, {}).get(rank_name, {}).get('perms', {})
    mk = types.InlineKeyboardMarkup(row_width=1)
    for pk, plabel, picon in RANK_PERMISSIONS:
        val = perms.get(pk, False)
        icon = '✅' if val else '❌'
        mk.add(types.InlineKeyboardButton(text=f'{icon} {plabel}', callback_data=f'rkp_tog_{pk}', style='primary' if val else 'danger', icon_custom_emoji_id=CE.get(picon, CE.get('cogwheel'))))
    mk.row(types.InlineKeyboardButton(text='تم', callback_data='rkp_done', style='primary', icon_custom_emoji_id=CE.get('check')))
    return mk

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('اضف رتبه '))
def cmd_add_rank(msg):
    if not require_group_admin(msg, section='prot_ranks'):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    rank_name = msg.text.strip()[len('اضف رتبه '):].strip()
    if not rank_name:
        reply_rich_text(msg, f'{ce('triangle')} اكتب اسم الرتبة\\.', parse_mode='MarkdownV2')
        return
    ranks = group_ranks.setdefault(msg.chat.id, {})
    if rank_name in ranks:
        reply_rich_text(msg, f'{ce('triangle')} الرتبة دي موجودة فعلاً\\.', parse_mode='MarkdownV2')
        return
    ranks[rank_name] = {'members': set(), 'perms': {}}
    _persist_group_ranks(msg.chat.id)
    reply_rich_text(msg, f'{ce('check')} تم إنشاء رتبة *{esc(rank_name)}*\\.\n{ce('bulb')} استخدم *صلاحيات رتبه {esc(rank_name)}* عشان تحدد تحكمها في البوت\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('حذف رتبه '))
def cmd_del_rank(msg):
    if not require_group_admin(msg, section='prot_ranks'):
        return
    rank_name = msg.text.strip()[len('حذف رتبه '):].strip()
    ranks = group_ranks.get(msg.chat.id, {})
    if rank_name not in ranks:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        reply_rich_text(msg, f'{ce('triangle')} الرتبة دي غير موجودة\\.', parse_mode='MarkdownV2')
        return
    del ranks[rank_name]
    _persist_group_ranks(msg.chat.id)
    reply_rich_text(msg, f'{ce('check')} تم حذف رتبة *{esc(rank_name)}*\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('صلاحيات رتبه '))
def cmd_rank_perms(msg):
    """يفتح قايمة أزرار لتحديد صلاحيات رتبة مخصصة — تحكمها في أقسام البوت
    زي المشرف بالظبط في القسم ده، من غير ما تكون أدمن فعلي في الجروب."""
    if not require_group_admin(msg, section='prot_ranks'):
        return
    rank_name = msg.text.strip()[len('صلاحيات رتبه '):].strip()
    if not rank_name:
        reply_rich_text(msg, f'{ce('triangle')} اكتب اسم الرتبة\\.', parse_mode='MarkdownV2')
        return
    ranks = group_ranks.setdefault(msg.chat.id, {})
    if rank_name not in ranks:
        reply_rich_text(msg, f'{ce('triangle')} الرتبة دي غير موجودة، اعملها الأول بـ اضف رتبه\\.', parse_mode='MarkdownV2')
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    _rank_perm_sessions[f'{msg.chat.id}_{msg.from_user.id}'] = rank_name
    reply_rich_text(msg, f'{ce('medal')} *اختر صلاحيات رتبة {esc(rank_name)}:*\n\n{ce('bulb')} اضغط على الصلاحية عشان تفعّلها أو تلغيها', reply_markup=_rank_perm_markup(msg.chat.id, rank_name), parse_mode='MarkdownV2')
_rank_perm_sessions = {}

@bot.callback_query_handler(func=lambda c: c.data.startswith('rkp_tog_') or c.data == 'rkp_done')
def cb_rank_perm_toggle(call):
    cid = call.message.chat.id
    uid = call.from_user.id
    session_key = f'{cid}_{uid}'
    rank_name = _rank_perm_sessions.get(session_key)
    if not rank_name or rank_name not in group_ranks.get(cid, {}):
        answer_callback_no_emoji(call.id, 'انتهت الجلسة، ابدأ تاني بـ صلاحيات رتبه.', show_alert=True)
        return
    if not has_bot_permission_ids(cid, uid, section='prot_ranks'):
        answer_callback_no_emoji(call.id, 'للمشرفين فقط!', show_alert=True)
        return
    if call.data == 'rkp_done':
        _rank_perm_sessions.pop(session_key, None)
        answer_callback_no_emoji(call.id, '✅ تم الحفظ')
        try:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            edit_rich_text(f'{ce('check')} تم حفظ صلاحيات رتبة *{esc(rank_name)}*\\.', cid, call.message.message_id, parse_mode='MarkdownV2')
        except Exception:
            pass
        return
    perm_key = call.data[len('rkp_tog_'):]
    if perm_key not in RANK_PERMISSION_KEYS:
        answer_callback_no_emoji(call.id, 'صلاحية غير معروفة')
        return
    rank = group_ranks.setdefault(cid, {}).setdefault(rank_name, {'members': set(), 'perms': {}})
    perms = rank.setdefault('perms', {})
    perms[perm_key] = not perms.get(perm_key, False)
    _persist_group_ranks(cid)
    answer_callback_no_emoji(call.id, '✅ تم التغيير' if perms[perm_key] else '❌ تم الإلغاء')
    try:
        edit_rich_reply_markup(cid, call.message.message_id, reply_markup=_rank_perm_markup(cid, rank_name))
    except Exception:
        pass

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'الرتب')
def cmd_list_ranks(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    ranks = group_ranks.get(msg.chat.id, {})
    if not ranks:
        reply_rich_text(msg, f'{ce('medal')} لا توجد رتب مضافة حتى الآن\\.\n{ce('bulb')} استخدم *اضف رتبه \\<الاسم\\>* لإنشاء رتبة', parse_mode='MarkdownV2')
        return
    lines = [f'{ce('medal')} *「 الرتب المخصصة 」*', f'{SEP}', '']
    perm_labels = {k: lbl for k, lbl, _ in RANK_PERMISSIONS}
    for i, (r, info) in enumerate(ranks.items(), 1):
        members = info.get('members', set())
        active_perms = [perm_labels[k] for k, v in info.get('perms', {}).items() if v and k in perm_labels]
        perms_txt = '، '.join((esc(p) for p in active_perms)) if active_perms else 'بلا صلاحيات بعد'
        lines.append(f'{ce('bolt')} *{i}\\-* {esc(r)} — {len(members)} عضو')
        lines.append(f'   {ce('cogwheel')} {perms_txt}')
    lines.append(f'\n{SEP}')
    lines.append(f'{ce('graph')} *الإجمالي:* {len(ranks)} رتبة')
    reply_rich_text(msg, '\n'.join(lines), parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('ترقيه '))
def cmd_rank_promote(msg):
    if not require_group_admin(msg, section='prot_ranks'):
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    rank_name = msg.text.strip()[len('ترقيه '):].strip()
    target = get_target_user(msg)
    if not target:
        reply_rich_text(msg, f'{ce('triangle')} لازم ترد على العضو\\.', parse_mode='MarkdownV2')
        return
    ranks = group_ranks.setdefault(msg.chat.id, {})
    if rank_name not in ranks:
        reply_rich_text(msg, f'{ce('triangle')} الرتبة دي غير موجودة، اعملها الأول بـ اضف رتبه\\.', parse_mode='MarkdownV2')
        return
    ranks[rank_name].setdefault('members', set()).add(target.id)
    _persist_group_ranks(msg.chat.id)
    reply_rich_text(msg, f'{ce('check')} تم ترقية {esc(target.first_name)} لرتبة *{esc(rank_name)}*\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('عزل '))
def cmd_rank_demote(msg):
    if not require_group_admin(msg, section='prot_ranks'):
        return
    rank_name = msg.text.strip()[len('عزل '):].strip()
    target = get_target_user(msg)
    ranks = group_ranks.get(msg.chat.id, {})
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not target or rank_name not in ranks or target.id not in ranks[rank_name].get('members', set()):
        reply_rich_text(msg, f'{ce('triangle')} العضو ده مالوش الرتبة دي\\.', parse_mode='MarkdownV2')
        return
    ranks[rank_name]['members'].discard(target.id)
    _persist_group_ranks(msg.chat.id)
    reply_rich_text(msg, f'{ce('check')} تم عزل {esc(target.first_name)} من رتبة *{esc(rank_name)}*\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('رتبه '))
def cmd_rank_info(msg):
    rank_name = msg.text.strip()[len('رتبه '):].strip()
    target = get_target_user(msg) or msg.from_user
    ranks = group_ranks.get(msg.chat.id, {})
    has_it = target.id in ranks.get(rank_name, {}).get('members', set())
    status = 'عضو فيها ✅' if has_it else 'ليس عضو فيها ❌'
    reply_rich_text(msg, f'{ce('medal')} *{esc(target.first_name)}* — رتبة *{esc(rank_name)}*: {status}', parse_mode='MarkdownV2')
group_replies = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('اضف رد عام '))
def cmd_add_reply(msg):
    if not require_group_admin(msg):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    body = msg.text.strip()[len('اضف رد عام '):].strip()
    sep = ' - ' if ' - ' in body else '-' if '-' in body else None
    if not sep:
        reply_rich_text(msg, f'{ce('triangle')} الصيغة: اضف رد عام الكلمة \\- الرد\\.', parse_mode='MarkdownV2')
        return
    trigger, response = body.split(sep, 1)
    trigger, response = (trigger.strip(), response.strip())
    if not trigger or not response:
        reply_rich_text(msg, f'{ce('triangle')} الصيغة: اضف رد عام الكلمة \\- الرد\\.', parse_mode='MarkdownV2')
        return
    group_replies.setdefault(msg.chat.id, {})[trigger] = {'type': 'exact', 'response': response}
    _persist_group_replies(msg.chat.id)
    reply_rich_text(msg, f'{ce('check')} تم إضافة الرد على *{esc(trigger)}*\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('اضف رد متعدد '))
def cmd_add_multi_reply(msg):
    if not require_group_admin(msg):
        return
    body = msg.text.strip()[len('اضف رد متعدد '):].strip()
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    sep = ' - ' if ' - ' in body else '-' if '-' in body else None
    if not sep:
        reply_rich_text(msg, f'{ce('triangle')} الصيغة: اضف رد متعدد الكلمة \\- رد1\\|رد2\\|رد3\\.', parse_mode='MarkdownV2')
        return
    trigger, responses_raw = body.split(sep, 1)
    trigger = trigger.strip()
    responses = [r.strip() for r in responses_raw.split('|') if r.strip()]
    if not trigger or not responses:
        reply_rich_text(msg, f'{ce('triangle')} الصيغة: اضف رد متعدد الكلمة \\- رد1\\|رد2\\|رد3\\.', parse_mode='MarkdownV2')
        return
    group_replies.setdefault(msg.chat.id, {})[trigger] = {'type': 'multi', 'response': responses}
    _persist_group_replies(msg.chat.id)
    reply_rich_text(msg, f'{ce('check')} تم إضافة رد متعدد على *{esc(trigger)}*\\.\n{ce('target')} عدد الردود: *{len(responses)}*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('اضف رد مميز '))
def cmd_add_smart_reply(msg):
    if not require_group_admin(msg):
        return
    body = msg.text.strip()[len('اضف رد مميز '):].strip()
    sep = ' - ' if ' - ' in body else '-' if '-' in body else None
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not sep:
        reply_rich_text(msg, f'{ce('triangle')} الصيغة: اضف رد مميز الكلمة \\- الرد\\.', parse_mode='MarkdownV2')
        return
    trigger, response = body.split(sep, 1)
    trigger, response = (trigger.strip(), response.strip())
    if not trigger or not response:
        reply_rich_text(msg, f'{ce('triangle')} الصيغة: اضف رد مميز الكلمة \\- الرد\\.', parse_mode='MarkdownV2')
        return
    group_replies.setdefault(msg.chat.id, {})[trigger] = {'type': 'contains', 'response': response}
    _persist_group_replies(msg.chat.id)
    reply_rich_text(msg, f'{ce('target')} تم إضافة رد مميز على *{esc(trigger)}*\\.\n{ce('sparkles')} سيرد حتى لو الكلمة في جملة\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('حذف رد ') and (not m.text.strip().startswith(('حذف رد انلاين ', 'حذف رد إنلاين '))))
def cmd_del_reply(msg):
    if not require_group_admin(msg):
        return
    trigger = msg.text.strip()[len('حذف رد '):].strip()
    replies = group_replies.get(msg.chat.id, {})
    if trigger not in replies:
        reply_rich_text(msg, f'{ce('triangle')} مفيش رد بهذا الاسم\\.', parse_mode='MarkdownV2')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    del replies[trigger]
    _persist_group_replies(msg.chat.id)
    reply_rich_text(msg, f'{ce('check')} تم حذف الرد\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الردود', 'ردود'))
def cmd_list_replies(msg):
    """بيعرض كل الردود المضافة في الجروب ده — العادية (اضف رد عام/متعدد/مميز)
    والإنلاين (اضف رد انلاين) مع بعض في قايمة واحدة، عشان تعرف تحذف أي
    واحد فيهم بالاسم."""
    replies = group_replies.get(msg.chat.id, {})
    inline_replies = load_admin_data().get('inline_replies', {}).get(str(msg.chat.id), {})
    if not replies and (not inline_replies):
        reply_rich_text(msg, f'{ce('chat')} لا توجد ردود مضافة حتى الآن\\.', parse_mode='MarkdownV2')
        return
    lines = [f'{ce('chat')} *「 الردود 」*', f'{SEP}', '']
    if replies:
        lines.append(f'{ce('eyes')} *الردود العادية* \\(حذف رد \\<كلمة\\>\\):')
        for k, v in replies.items():
            if isinstance(v, str):
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                lines.append(f'{ce('target')} *{esc(k)}* ← {esc(v)}')
            elif v.get('type') == 'multi':
                lines.append(f'{ce('sparkles')} *{esc(k)}* ← {len(v['response'])} ردود عشوائية')
            elif v.get('type') == 'contains':
                lines.append(f'{ce('eyes')} *{esc(k)}* ← {esc(v['response'])} \\(مميز\\)')
            else:
                lines.append(f'{ce('target')} *{esc(k)}* ← {esc(v.get('response', ''))}')
    if inline_replies:
        if replies:
            lines.append('')
        lines.append(f'{ce('ribbon')} *الردود الإنلاين* \\(حذف رد انلاين \\<كلمة\\>\\):')
        for k in inline_replies:
            lines.append(f'{ce('target')} *{esc(k)}*')
    lines.append(f'\n{SEP}')
    lines.append(f'{ce('graph')} *الإجمالي:* {len(replies) + len(inline_replies)} رد')
    reply_rich_text(msg, '\n'.join(lines), parse_mode='MarkdownV2')
_INLINE_REPLY_STYLE_ICON = {'primary': 'check', 'danger': 'fire', 'success': 'star_o'}

def _norm_trigger(s: str) -> str:
    """بتوحّد شكل الكلمة (الترigger) قبل أي مقارنة: بتشيل المسافات من
    الطرفين، بتوحّد أي مسافات متكررة جوه الكلمة لمسافة واحدة، وبتحول
    لحروف صغيرة (بيفرق مع الإنجليزي بس، عربي مش بيتأثر). المفروض تتستخدم
    دي في *كل* مكان بيقارن trigger عشان الإضافة والحذف يفهموا بعض بنفس
    الطريقة بالظبط."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not s:
        return ''
    return re.sub('\\s+', ' ', s.strip()).lower()

def check_inline_reply(msg):
    """يتفقد لو نص الرسالة (الرسالة كلها بالظبط، مش أي جزء منها) بيطابق
    كلمة مضافة (رد إنلاين) خاصة بالجروب ده، ويرد بـ HTML + صورة/زرار لو
    موجودين. المطابقة بالكلمة لوحدها فقط — لو الكلمة جت جوه جملة تانية
    مش بيرد، بالظبط زي "اضف رد عام" العادي."""
    if not msg.text:
        return False
    dd = load_admin_data()
    replies = dd.get('inline_replies', {}).get(str(msg.chat.id), {})
    if not replies:
        return False
    text_norm = _norm_trigger(msg.text)
    for trigger, data in replies.items():
        if text_norm == _norm_trigger(trigger):
            mk = None
            if data.get('button_text') and data.get('button_url'):
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                mk = types.InlineKeyboardMarkup()
                btn_style = data.get('style', 'primary')
                btn_icon = _INLINE_REPLY_STYLE_ICON.get(btn_style, 'check')
                mk.row(types.InlineKeyboardButton(text=data['button_text'], url=data['button_url'], style=btn_style, icon_custom_emoji_id=CE[btn_icon]))
            try:
                if data.get('photo'):
                    send_rich_media_photo(msg.chat.id, data['photo'], caption=data.get('response', ''), reply_markup=mk, parse_mode='HTML', reply_to_message_id=msg.message_id)
                else:
                    reply_rich_text(msg, data.get('response', ''), reply_markup=mk, parse_mode='HTML')
            except Exception as e:
                log_err('check_inline_reply', e)
            return True
    return False
_DEL_ALL_INLINE_PHRASES = ('حذف رد انلاين كله 🗑️', 'حذف رد إنلاين كله 🗑️')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in _DEL_ALL_INLINE_PHRASES)
def cmd_del_all_inline_replies(msg):
    """حذف كل الردود الإنلاين في الجروب ده مرة واحدة. لازم الإيموجي 🗑️
    بالظبط بعد كلمة 'كله' — ده عشان الأمر ميتلخبطش مع حذف رد إنلاين
    اسمه فعلاً 'كله' (لو حد ضاف رد بالكلمة دي)."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not is_developer(msg.from_user.id):
        return
    chat_key = str(msg.chat.id)
    removed = {'n': 0}

    def _upd(d):
        by_chat = d.setdefault('inline_replies', {})
        removed['n'] = len(by_chat.get(chat_key, {}))
        by_chat[chat_key] = {}
    update_admin_data(_upd)
    if not removed['n']:
        reply_rich_text(msg, f'{ce('triangle')} مفيش ردود إنلاين في الجروب ده أصلاً\\.', parse_mode='MarkdownV2')
        return
    reply_rich_text(msg, f'{ce('check')} تم حذف كل الردود الإنلاين في الجروب ده \\({removed['n']}\\)\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith(('حذف رد انلاين ', 'حذف رد إنلاين ')) and (m.text.strip() not in _DEL_ALL_INLINE_PHRASES))
def cmd_del_inline_reply(msg):
    if not is_developer(msg.from_user.id):
        return
    prefix = 'حذف رد انلاين ' if msg.text.strip().startswith('حذف رد انلاين ') else 'حذف رد إنلاين '
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    trigger = msg.text.strip()[len(prefix):].strip()
    if not trigger:
        reply_rich_text(msg, f'{ce('triangle')} الصيغة: حذف رد انلاين الكلمة\\.', parse_mode='MarkdownV2')
        return
    chat_key = str(msg.chat.id)
    trigger_norm = _norm_trigger(trigger)
    found = {'ok': False, 'actual_key': None}

    def _upd(d):
        chat_replies = d.setdefault('inline_replies', {}).setdefault(chat_key, {})
        for key in list(chat_replies.keys()):
            if _norm_trigger(key) == trigger_norm:
                del chat_replies[key]
                found['ok'] = True
                found['actual_key'] = key
                break
    update_admin_data(_upd)
    if not found['ok']:
        reply_rich_text(msg, f'{ce('triangle')} مفيش رد إنلاين بهذا الاسم في الجروب ده\\.', parse_mode='MarkdownV2')
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    reply_rich_text(msg, f'{ce('check')} تم حذف الرد الإنلاين على *{esc(found['actual_key'])}*\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('اضف رد انلاين', 'اضف رد إنلاين'))
def cmd_add_inline_reply(msg):
    if not is_developer(msg.from_user.id):
        return
    ADMIN_STATE[msg.from_user.id] = {'action': 'inline_reply_trigger', 'chat_id': msg.chat.id}
    reply_rich_text(msg, f'\n{ce('chat')} *《 إضافة رد إنلاين 》*\n\n{ce('sparkles')} *الخطوة ١ — ابعت الكلمة اللي عايز البوت يرد عليها*\n', parse_mode='MarkdownV2')

@bot.callback_query_handler(func=lambda c: c.data.startswith('irclr_'))
def cb_inline_reply_color(call):
    uid = call.from_user.id
    state = ADMIN_STATE.get(uid)
    if not state or state.get('action') != 'inline_reply_color':
        answer_callback_no_emoji(call.id)
        return
    style = call.data.split('_', 1)[1]
    data = state.get('data', {})
    data['style'] = style
    ADMIN_STATE[uid] = {'action': 'inline_reply_button', 'trigger': state['trigger'], 'data': data, 'chat_id': state.get('chat_id')}
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    answer_callback_no_emoji(call.id, '✅ تم اختيار اللون')
    try:
        edit_rich_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    except Exception:
        pass
    send_rich_text(call.message.chat.id, f'\n{ce('target')} *الخطوة ٤ — ابعت اسم الزرار ورابطه بالشكل:*\n`اسم الزرار - https://...`\n{ce('bulb')} *أو اكتب* `تخطي` *لو مش عايز زرار \\(Inline Keyboard Button\\) مع الرد*\n', parse_mode='MarkdownV2')

def check_custom_reply(msg):
    """يتفقد لو نص الرسالة بيطابق رد مخصص محفوظ، ويرجع True لو رد."""
    replies = group_replies.get(msg.chat.id, {})
    text = msg.text.strip()
    for trigger, data in replies.items():
        if isinstance(data, str):
            if text == trigger:
                reply_rich_text(msg, f'{ce('robot')} *{esc(data)}*', parse_mode='MarkdownV2')
                return True
            continue
        rtype = data.get('type', 'exact')
        response = data.get('response', '')
        if rtype == 'exact' and text == trigger:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            reply_rich_text(msg, f'{ce('robot')} *{esc(response)}*', parse_mode='MarkdownV2')
            return True
        elif rtype == 'contains' and trigger.lower() in text.lower():
            reply_rich_text(msg, f'{ce('target')} *{esc(response)}*', parse_mode='MarkdownV2')
            return True
        elif rtype == 'multi' and text == trigger:
            chosen = random.choice(response)
            reply_rich_text(msg, f'{ce('sparkles')} *{esc(chosen)}*', parse_mode='MarkdownV2')
            return True
    return False
SARAHA_QS_FALLBACK = ['صراحة، أكتر حاجة ندمت عليها؟', 'صراحة، حد عرفك بيتكلم عليك وراك؟', 'صراحة، سر مكنتش تحب أحد يعرفه؟', 'صراحة، حلمك اللي مستحيل تحققه؟', 'صراحة، آخر مرة عيطت فيها كانت إمتى وليه؟', 'صراحة، لو قدرت ترجع الوقت هترجع إمتى؟', 'صراحة، الشخص اللي بتفكر فيه دلوقتي مين؟', 'صراحة، أكتر حاجة بتخوفك في الحياة إيه؟']
RIDDLES_FALLBACK = [('شيء كلما أخذت منه كبر؟', 'الحفرة'), ('ما هو الشيء الذي يمشي بلا رجلين؟', 'الوقت'), ('ما هو الشيء الذي له عين ولا يرى؟', 'الإبرة'), ('ما له أسنان ولا يعض؟', 'المشط'), ('ما هو البيت الذي بلا أبواب ولا نوافذ؟', 'البيضة'), ('يطير بلا أجنحة ويبكي بلا عيون؟', 'السحاب')]

def clean_ai_text(text: str) -> str:
    """بينضف رد الـ Gemini API من أي حاجة مش مفروض تظهر للمستخدم:
    code fences (```txt / ``` ...)، تعليقات (// أو #)، وأي علامات اقتباس
    زايدة حوالين الرد كله."""
    if not text:
        return text
    t = text.strip()
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    t = re.sub('^```[a-zA-Z]*\\n?', '', t)
    t = re.sub('\\n?```$', '', t)
    t = t.strip()
    lines = [ln for ln in t.split('\n') if not ln.strip().startswith(('//', '#'))]
    t = '\n'.join(lines).strip()
    if len(t) >= 2 and t[0] == t[-1] and (t[0] in ('"', "'", '«', '”')):
        t = t[1:-1].strip()
    return t

def fetch_google_saraha() -> str:
    """يجيب سؤال صراحة ذكي من Gemini API"""
    try:
        url = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
        params = {'key': GOOGLE_API_KEY}
        payload = {'contents': [{'parts': [{'text': 'اكتب سؤال صراحة واحد فقط باللهجة المصرية العامية، يكون شيق ومثير للاهتمام ويخلي الناس تتفاعل، عن المشاعر أو الذكريات أو الأحلام أو العلاقات. اكتب السؤال فقط بدون أي شرح أو إضافة.'}]}], 'generationConfig': {'maxOutputTokens': 100, 'temperature': 1.0}}
        resp = requests.post(url, params=params, json=payload, timeout=8)
        resp.raise_for_status()
        data = resp.json()
        text = data['candidates'][0]['content']['parts'][0]['text'].strip()
        text = clean_ai_text(text)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if text:
            return text
    except Exception as e:
        log_err('fetch_google_saraha', e)
    return random.choice(SARAHA_QS_FALLBACK)

def fetch_google_riddle() -> tuple:
    """يجيب فزورة ذكية من Gemini API"""
    try:
        url = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
        params = {'key': GOOGLE_API_KEY}
        payload = {'contents': [{'parts': [{'text': 'اكتب فزورة عربية واحدة ممتعة مع حلها. الشكل المطلوب بالضبط:\nسؤال: [الفزورة هنا]\nحل: [الحل هنا]\nلا تضيف أي نص إضافي.'}]}], 'generationConfig': {'maxOutputTokens': 150, 'temperature': 0.9}}
        resp = requests.post(url, params=params, json=payload, timeout=8)
        resp.raise_for_status()
        data = resp.json()
        text = data['candidates'][0]['content']['parts'][0]['text'].strip()
        text = clean_ai_text(text)
        lines = text.split('\n')
        q, a = ('', '')
        for line in lines:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            if line.startswith('سؤال:'):
                q = line.replace('سؤال:', '').strip()
            elif line.startswith('حل:'):
                a = line.replace('حل:', '').strip()
        if q and a:
            return (q, a)
    except Exception as e:
        log_err('fetch_google_riddle', e)
    return random.choice(RIDDLES_FALLBACK)

def fetch_google_question() -> str:
    """يجيب سؤال عشوائي ممتع من Gemini"""
    try:
        url = 'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
        params = {'key': GOOGLE_API_KEY}
        payload = {'contents': [{'parts': [{'text': 'اكتب سؤال واحد فقط بالعربي ممتع للنقاش في مجموعة تليجرام، يكون عن الحياة أو المشاعر أو الخيارات الصعبة أو السيناريوهات المثيرة. السؤال فقط بدون شرح.'}]}], 'generationConfig': {'maxOutputTokens': 100, 'temperature': 1.1}}
        resp = requests.post(url, params=params, json=payload, timeout=8)
        resp.raise_for_status()
        data = resp.json()
        return clean_ai_text(data['candidates'][0]['content']['parts'][0]['text'].strip())
    except Exception as e:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        log_err('fetch_google_question', e)
    return random.choice(SARAHA_QS_FALLBACK)

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('صراحه', 'صص'))
def cmd_saraha(msg):
    wait = reply_rich_text(msg, f'{ce('loading')} جاري التفكير\\.\\.\\.', parse_mode='MarkdownV2')
    q = fetch_google_saraha()
    try:
        bot.delete_message(msg.chat.id, wait.message_id)
    except:
        pass
    reply_rich_text(msg, f'{ce('chat')} *صراحة بصراحة:*\n\n{esc(q)}', parse_mode='MarkdownV2')
_riddle_answers = {}
_riddle_chats = {}
_riddle_solved = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('فزوره', 'فزورة', 'ف'))
def cmd_riddle(msg):
    wait = reply_rich_text(msg, f'{ce('loading')} جاري التفكير\\.\\.\\.', parse_mode='MarkdownV2')
    q, a = fetch_google_riddle()
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        bot.delete_message(msg.chat.id, wait.message_id)
    except:
        pass
    mk = types.InlineKeyboardMarkup()
    mk.row(types.InlineKeyboardButton(text='💡 اظهر الحل', callback_data='riddle_show_PLACEHOLDER', style='primary', icon_custom_emoji_id=CE['bulb']))
    sent = reply_rich_text(msg, f'{ce('question')} *「 فزورة 」*\n{SEP}\n\n{esc(q)}\n\n{SEP}\n{ce('bulb')} اكتب إجابتك أو اضغط *اظهر الحل*', reply_markup=mk, parse_mode='MarkdownV2')
    real_mid = sent.message_id
    mk2 = types.InlineKeyboardMarkup()
    mk2.row(types.InlineKeyboardButton(text='💡 اظهر الحل', callback_data=f'riddle_show_{real_mid}', style='primary', icon_custom_emoji_id=CE['bulb']))
    try:
        edit_rich_reply_markup(msg.chat.id, real_mid, reply_markup=mk2)
    except Exception:
        pass
    _riddle_answers[real_mid] = a
    _riddle_chats[msg.chat.id] = real_mid
    _riddle_solved[real_mid] = False

@bot.callback_query_handler(func=lambda c: c.data.startswith('riddle_show_'))
def cb_riddle_show(call):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        mid = int(call.data.replace('riddle_show_', ''))
    except Exception:
        answer_callback_no_emoji(call.id, 'خطأ!', show_alert=True)
        return
    answer = _riddle_answers.get(mid, '؟')
    _riddle_solved[mid] = True
    chat_id = call.message.chat.id
    _riddle_chats.pop(chat_id, None)
    answer_callback_no_emoji(call.id, f'💡 الحل هو: {answer}', show_alert=True)
    try:
        edit_rich_reply_markup(chat_id, mid, reply_markup=None)
    except Exception:
        pass
    try:
        send_rich_text(chat_id, f'{ce('bulb')} *الحل:* _{esc(answer)}_\n{ce('eyes')} طلب الحل: *{esc(call.from_user.first_name)}*\n{ce('cross')} *اللعبة انتهت\\!*', parse_mode='MarkdownV2')
    except Exception:
        pass

def _riddle_answer_filter(m):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """فلتر: لو في فزورة نشطة في الجروب ده"""
    if not is_group(m) or not m.text:
        return False
    active_mid = _riddle_chats.get(m.chat.id)
    if not active_mid:
        return False
    if _riddle_solved.get(active_mid, True):
        return False
    t = m.text.strip()
    if t.startswith('=') or len(t) < 1:
        return False
    return True

@bot.message_handler(func=_riddle_answer_filter)
def handle_riddle_answer(msg):
    chat_id = msg.chat.id
    active_mid = _riddle_chats.get(chat_id)
    if not active_mid:
        return
    answer = _riddle_answers.get(active_mid, '')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    guess = msg.text.strip()
    if guess.lower().strip() == answer.lower().strip():
        _riddle_solved[active_mid] = True
        del _riddle_chats[chat_id]
        try:
            edit_rich_reply_markup(chat_id, active_mid, reply_markup=None)
        except Exception:
            pass
        reply_rich_text(msg, f'{ce('party')} *إجابة صح\\!* {ce('medal')}\n\n{ce('bulb')} الحل: _{esc(answer)}_', parse_mode='MarkdownV2')
    else:
        reply_rich_text(msg, f'{ce('cross')} *إجابة خاطئة\\!*\n{ce('bulb')} الإجابة هي: _{esc(answer)}_', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('اسئله', 'اسئلة', 'كت'))
def cmd_random_question(msg):
    wait = reply_rich_text(msg, f'{ce('loading')} جاري التفكير\\.\\.\\.', parse_mode='MarkdownV2')
    q = fetch_google_question()
    try:
        bot.delete_message(msg.chat.id, wait.message_id)
    except:
        pass
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    reply_rich_text(msg, f'{ce('question')} *سؤال اليوم:*\n\n{esc(q)}', parse_mode='MarkdownV2')
captcha_settings = {}
pending_captcha = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تفعيل الكابتشا', 'تفعيل Captcha'))
def enable_captcha(msg):
    if not require_group_admin(msg):
        return
    captcha_settings[msg.chat.id] = True
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('captcha')} تم تفعيل الكابتشا\\.\n{ce('stopwatch')} العضو الجديد لازم يحل مسألة بسيطة قبل ما يقدر يكتب\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تعطيل الكابتشا', 'الغاء الكابتشا'))
def disable_captcha(msg):
    if not require_group_admin(msg):
        return
    captcha_settings[msg.chat.id] = False
    _persist_group_feature_settings()
    reply_rich_text(msg, f'{ce('check')} تم تعطيل الكابتشا\\.', parse_mode='MarkdownV2')

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def start_captcha_for(chat_id, user):
    a, b = (random.randint(1, 9), random.randint(1, 9))
    answer = a + b
    key = (chat_id, user.id)
    try:
        bot.restrict_chat_member(chat_id, user.id, can_send_messages=False)
    except Exception:
        pass
    mk = types.InlineKeyboardMarkup(row_width=2)
    options = {answer}
    while len(options) < 4:
        options.add(random.randint(2, 18))
    options = list(options)
    random.shuffle(options)
    for opt in options:
        mk.add(types.InlineKeyboardButton(str(opt), callback_data=f'captcha_{user.id}_{opt}', style='danger', icon_custom_emoji_id=CE['captcha']))
    try:
        sent = send_rich_text(chat_id, f'{ce('captcha')} أهلاً *{esc(user.first_name)}*\\!\n{ce('question')} كام \\= *{a} \\+ {b}*؟\n{ce('stopwatch')} عندك دقيقتين ولو ماحليتش هاتُطرد\\.', reply_markup=mk, parse_mode='MarkdownV2')
        pending_captcha[key] = {'answer': answer, 'msg_id': sent.message_id, 'expires_at': time.time() + 120}
        threading.Thread(target=_expire_captcha, args=(key, sent.message_id), daemon=True).start()
    except Exception as e:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        log_err('start_captcha_for', e)

def _expire_captcha(key, msg_id):
    time.sleep(120)
    challenge = pending_captcha.get(key)
    if not challenge or challenge.get('msg_id') != msg_id or time.time() < challenge.get('expires_at', 0):
        return
    pending_captcha.pop(key, None)
    chat_id, user_id = key
    try:
        bot.ban_chat_member(chat_id, user_id)
        bot.unban_chat_member(chat_id, user_id, only_if_banned=True)
    except Exception as exc:
        log_err('captcha_timeout_kick', exc)
    try:
        bot.delete_message(chat_id, msg_id)
    except Exception:
        pass

@bot.callback_query_handler(func=lambda c: c.data.startswith('captcha_'))
def cb_captcha(call):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        _, uid_s, chosen_s = call.data.split('_')
        uid, chosen = (int(uid_s), int(chosen_s))
    except (ValueError, TypeError):
        answer_callback_no_emoji(call.id, 'اختيار كابتشا غير صالح.', show_alert=True)
        return
    if call.from_user.id != uid:
        answer_callback_no_emoji(call.id, 'الكابتشا دي مش بتاعتك!', show_alert=True)
        return
    cid = call.message.chat.id
    key = (cid, uid)
    challenge = pending_captcha.get(key)
    if not challenge or challenge.get('msg_id') != call.message.message_id or time.time() >= challenge.get('expires_at', 0):
        pending_captcha.pop(key, None)
        answer_callback_no_emoji(call.id, 'انتهت مهلة التحقق.', show_alert=True)
        return
    if chosen == challenge['answer']:
        try:
            bot.restrict_chat_member(cid, uid, can_send_messages=True, can_send_media_messages=True, can_send_other_messages=True, can_add_web_page_previews=True)
        except Exception:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            pass
        pending_captcha.pop(key, None)
        answer_callback_no_emoji(call.id, 'تم التحقق بنجاح ✅')
        safe_edit(cid, call.message.message_id, f'{ce('check')} تم تفعيل العضو بنجاح\\.', None)
    else:
        answer_callback_no_emoji(call.id, 'إجابة غلط، حاول تاني!', show_alert=True)
night_mode_settings = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('تفعيل الوضع الليلي '))
def enable_night_mode(msg):
    if not require_group_admin(msg):
        return
    parts = msg.text.strip().split()
    if len(parts) != 5 or not parts[3].isdigit() or (not parts[4].isdigit()):
        reply_rich_text(msg, f'{ce('triangle')} الصيغة: تفعيل الوضع الليلي \\<من ساعة\\> \\<الى ساعة\\>\n{ce('moon')} مثال: تفعيل الوضع الليلي 0 6', parse_mode='MarkdownV2')
        return
    f_h, t_h = (int(parts[3]), int(parts[4]))
    night_mode_settings[msg.chat.id] = {'enabled': True, 'from': f_h % 24, 'to': t_h % 24}
    reply_rich_text(msg, f'{ce('moon')} تم تفعيل الوضع الليلي من الساعة *{f_h}* للساعة *{t_h}* \\(بتوقيت مصر\\)\\.', parse_mode='MarkdownV2')

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تعطيل الوضع الليلي', 'الغاء الوضع الليلي'))
def disable_night_mode(msg):
    if not require_group_admin(msg):
        return
    night_mode_settings[msg.chat.id] = {'enabled': False}
    reply_rich_text(msg, f'{ce('check')} تم تعطيل الوضع الليلي\\.', parse_mode='MarkdownV2')

def night_mode_loop():
    """ثريد خلفي يفحص كل دقيقة لو لازم يقفل/يفتح المجموعة بسبب الوضع الليلي."""
    locked_now = {}
    while True:
        try:
            now_hour = datetime.now(EGYPT_TZ).hour
            for chat_id, cfg in list(night_mode_settings.items()):
                if not cfg.get('enabled'):
                    continue
                f_h, t_h = (cfg['from'], cfg['to'])
                if f_h <= t_h:
                    is_night = f_h <= now_hour < t_h
                else:
                    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                    is_night = now_hour >= f_h or now_hour < t_h
                if is_night and (not locked_now.get(chat_id)):
                    try:
                        bot.set_chat_permissions(chat_id, types.ChatPermissions(can_send_messages=False))
                        send_rich_text(chat_id, f'{ce('moon')} تم تفعيل الوضع الليلي تلقائياً، نتقابل الصبح\\!', parse_mode='MarkdownV2')
                    except Exception:
                        pass
                    locked_now[chat_id] = True
                elif not is_night and locked_now.get(chat_id):
                    try:
                        bot.set_chat_permissions(chat_id, types.ChatPermissions(can_send_messages=True, can_send_media_messages=True, can_send_other_messages=True, can_add_web_page_previews=True, can_invite_users=True))
                        send_rich_text(chat_id, f'{ce('sparkles')} صباح الخير\\! تم إلغاء الوضع الليلي\\.', parse_mode='MarkdownV2')
                    except Exception:
                        pass
                    locked_now[chat_id] = False
        except Exception as e:
            log_err('night_mode_loop', e)
        time.sleep(60)
tag_protect_settings = {}

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تفعيل تنبيه التاج', 'تفعيل منع التاج'))
def enable_tag_protect(msg):
    if not require_group_admin(msg):
        return
    tag_protect_settings[msg.chat.id] = True
    reply_rich_text(msg, f'{ce('bell')} تم تفعيل حماية من التاج الجماعي\\.\n{ce('triangle')} أي رسالة فيها أكتر من 5 منشنز هتُحذف ويُكتم صاحبها\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تعطيل تنبيه التاج', 'الغاء منع التاج'))
def disable_tag_protect(msg):
    if not require_group_admin(msg):
        return
    tag_protect_settings[msg.chat.id] = False
    reply_rich_text(msg, f'{ce('check')} تم تعطيل حماية التاج\\.', parse_mode='MarkdownV2')

def tag_spam_filter(m):
    if not is_group(m) or not m.text:
        return False
    if not tag_protect_settings.get(m.chat.id, False):
        return False
    if m.from_user and is_chat_admin(m.chat.id, m.from_user.id):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return False
    mention_count = sum((1 for e in m.entities or [] if e.type in ('mention', 'text_mention')))
    return mention_count > 5

@bot.message_handler(func=tag_spam_filter, content_types=['text'])
def cmd_tag_spam_action(msg):
    try:
        bot.delete_message(msg.chat.id, msg.message_id)
        bot.restrict_chat_member(msg.chat.id, msg.from_user.id, can_send_messages=False)
        send_rich_text(msg.chat.id, f'{ce('mute_on')} تم كتم *{esc(msg.from_user.first_name)}* بسبب التاج الجماعي \\(سبام منشن\\)\\.', parse_mode='MarkdownV2')
    except Exception as e:
        log_err('tag spam action', e)

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('رابط المجموعة', 'رابط المجموعه', 'رابط الجروب'))
def cmd_group_link(msg):
    if not require_group_admin(msg):
        return
    try:
        link = bot.export_chat_invite_link(msg.chat.id)
        reply_rich_text(msg, f'{ce('link2')} *رابط المجموعة:*\n{esc(link)}', parse_mode='MarkdownV2')
    except Exception as e:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        reply_rich_text(msg, f'{ce('warn')} تعذر جلب الرابط: `{esc(str(e))}`', parse_mode='MarkdownV2')
approval_mode_settings = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تفعيل وضع الموافقة', 'تفعيل الموافقه'))
def enable_approval_mode(msg):
    if not require_group_admin(msg):
        return
    approval_mode_settings[msg.chat.id] = True
    reply_rich_text(msg, f'{ce('approve')} تم تفعيل وضع الموافقة\\.\n{ce('person_add')} أي طلب انضمام هيوصل للمشرفين عشان يوافقوا عليه يدوياً\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تعطيل وضع الموافقة', 'الغاء وضع الموافقة'))
def disable_approval_mode(msg):
    if not require_group_admin(msg):
        return
    approval_mode_settings[msg.chat.id] = False
    reply_rich_text(msg, f'{ce('check')} تم تعطيل وضع الموافقة\\.', parse_mode='MarkdownV2')

@bot.chat_join_request_handler()
def on_join_request(request):
    chat_id = request.chat.id
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not approval_mode_settings.get(chat_id, False):
        return
    user = request.from_user
    mk = types.InlineKeyboardMarkup(row_width=2)
    mk.row(dbtn('قبول', 'approve', callback_data=f'joinreq_ok_{chat_id}_{user.id}'), dbtn('رفض', 'redx', callback_data=f'joinreq_no_{chat_id}_{user.id}'))
    try:
        send_rich_text(chat_id, f'{ce('person_add')} طلب انضمام جديد من *{esc(user.first_name)}*\\.\n{ce('info_box')} الآيدي: `{user.id}`', reply_markup=mk, parse_mode='MarkdownV2')
    except Exception as e:
        log_err('on_join_request', e)

@bot.callback_query_handler(func=lambda c: c.data.startswith('joinreq_'))
def cb_join_request(call):
    _, action, chat_id_s, uid_s = call.data.split('_')
    chat_id, uid = (int(chat_id_s), int(uid_s))
    if not is_chat_admin(chat_id, call.from_user.id):
        answer_callback_no_emoji(call.id, 'للمشرفين فقط!', show_alert=True)
        return
    try:
        if action == 'ok':
            bot.approve_chat_join_request(chat_id, uid)
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            answer_callback_no_emoji(call.id, 'تم القبول ✅')
            safe_edit(chat_id, call.message.message_id, f'{ce('check')} تم قبول طلب الانضمام\\.', None)
        else:
            bot.decline_chat_join_request(chat_id, uid)
            answer_callback_no_emoji(call.id, 'تم الرفض ❌')
            safe_edit(chat_id, call.message.message_id, f'{ce('redx')} تم رفض طلب الانضمام\\.', None)
    except Exception as e:
        answer_callback_no_emoji(call.id, f'خطأ: {e}', show_alert=True)
guard_settings = {}
join_tracker = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تفعيل البوت الحارس',))
def enable_guard(msg):
    if not require_group_admin(msg):
        return
    guard_settings[msg.chat.id] = True
    reply_rich_text(msg, f'{ce('guard')} تم تفعيل البوت الحارس\\.\n{ce('triangle')} لو دخل أكتر من 5 أعضاء في 10 ثواني هيتقيدوا تلقائياً لحد ما يراجعهم مشرف\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تعطيل البوت الحارس', 'الغاء البوت الحارس'))
def disable_guard(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not require_group_admin(msg):
        return
    guard_settings[msg.chat.id] = False
    reply_rich_text(msg, f'{ce('check')} تم تعطيل البوت الحارس\\.', parse_mode='MarkdownV2')

def guard_check(msg):
    if not guard_settings.get(msg.chat.id, False):
        return
    now = time.time()
    arr = join_tracker.setdefault(msg.chat.id, [])
    newcomers = [u for u in msg.new_chat_members or [] if not u.is_bot]
    arr.extend([now] * len(newcomers))
    while arr and now - arr[0] > 10:
        arr.pop(0)
    if len(arr) >= 5:
        for user in newcomers:
            try:
                bot.restrict_chat_member(msg.chat.id, user.id, can_send_messages=False)
            except Exception:
                pass
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            send_rich_text(msg.chat.id, f'{ce('guard')} تم رصد دخول جماعي مشبوه \\(رشق\\)، تم تقييد الأعضاء الجدد تلقائياً لحد مراجعة المشرفين\\.', parse_mode='MarkdownV2')
        except Exception:
            pass

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('انطقي '))
def cmd_speak(msg):
    if not require_group_admin(msg):
        return
    text_to_say = msg.text.strip()[len('انطقي '):].strip()
    if not text_to_say:
        reply_rich_text(msg, f'{ce('triangle')} اكتب النص بعد الأمر\\.', parse_mode='MarkdownV2')
        return
    try:
        bot.delete_message(msg.chat.id, msg.message_id)
    except Exception:
        pass
    try:
        send_rich_text(msg.chat.id, esc(text_to_say), parse_mode='MarkdownV2')
    except Exception:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        send_rich_text(msg.chat.id, text_to_say)

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('وش يقول؟ ') and m.reply_to_message)
def cmd_translate_speak(msg):
    """يترجم محتوى رسالة مردود عليها"""
    if not is_group(msg):
        return
    lang = msg.text.strip()[len('وش يقول؟ '):].strip()
    original = msg.reply_to_message.text or msg.reply_to_message.caption or ''
    if not original:
        reply_rich_text(msg, f'{ce('triangle')} الرسالة دي مالهاش نص\\.', parse_mode='MarkdownV2')
        return
    try:
        url = f'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent'
        params = {'key': GOOGLE_API_KEY}
        payload = {'contents': [{'parts': [{'text': f'ترجم الجملة دي للـ {lang}: {original}\nاكتب الترجمة بس بدون أي شرح.'}]}], 'generationConfig': {'maxOutputTokens': 200}}
        resp = requests.post(url, params=params, json=payload, timeout=8)
        translation = clean_ai_text(resp.json()['candidates'][0]['content']['parts'][0]['text'].strip())
        reply_rich_text(msg, f'{ce('globe2')} *الترجمة:*\n\n{esc(translation)}', parse_mode='MarkdownV2')
    except Exception as e:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        reply_rich_text(msg, f'{ce('warn')} تعذر الترجمة: `{esc(str(e))}`', parse_mode='MarkdownV2')
member_titles = {}

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('صلاحياتي', 'صلاحيات'))
def cmd_my_permissions(msg):
    if not is_group(msg):
        return
    try:
        member = bot.get_chat_member(msg.chat.id, msg.from_user.id)
        status = member.status
        name = esc(msg.from_user.first_name)
        uid = msg.from_user.id
        if status == 'creator':
            reply_rich_text(msg, f'{ce('trophy')} *{name}*\n{SEP}\n{ce('bolt')} الرتبة: *مالك المجموعة*\n{ce('sparkles')} جميع الصلاحيات ممنوحة تلقائياً', parse_mode='MarkdownV2')
            return
        if status != 'administrator':
            lqab = member_titles.get((msg.chat.id, uid), '')
            lqab_line = f'\n{ce('ribbon')} اللقب: *{esc(lqab)}*' if lqab else ''
            rank_perms = user_rank_perms(msg.chat.id, uid)
            active_perms = [lbl for k, lbl, _ in RANK_PERMISSIONS if rank_perms.get(k)]
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            perms_line = ''
            if active_perms:
                perms_line = f'\n{ce('cogwheel')} *صلاحيات من رتبة مخصصة:*\n' + '\n'.join((f'{ce('check')} {esc(p)}' for p in active_perms))
            reply_rich_text(msg, f'{ce('eyes')} *{name}*{lqab_line}\n{SEP}\n{ce('graph')} الرتبة: *عضو عادي*{perms_line}', parse_mode='MarkdownV2')
            return
        lqab = member_titles.get((msg.chat.id, uid), '')
        lines = [f'{ce('medal')} *{name}*', f'{SEP}', f'{ce('graph')} الرتبة: *مشرف*']
        if lqab:
            lines.append(f'{ce('ribbon')} اللقب: *{esc(lqab)}*')
        lines.append(f'\n{ce('cogwheel')} *الصلاحيات:*')
        lines.append('')

        def perm_line(label, val, icon):
            state = ce('check') if val else ce('cross')
            return f'{state} *{label}*'
        p = member
        lines.append(perm_line('تغيير معلومات المجموعة', getattr(p, 'can_change_info', False), 'cogwheel'))
        lines.append(perm_line('حذف رسائل', getattr(p, 'can_delete_messages', False), 'trash'))
        lines.append(perm_line('حظر اعضاء', getattr(p, 'can_restrict_members', False), 'ban_on'))
        lines.append(perm_line('دعوة اعضاء', getattr(p, 'can_invite_users', False), 'handshake'))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        lines.append(perm_line('تثبيت الرسائل', getattr(p, 'can_pin_messages', False), 'flag_in'))
        lines.append(perm_line('إدارة المكالمات', getattr(p, 'can_manage_video_chats', False), 'mic'))
        lines.append(perm_line('إدارة الستوريات', getattr(p, 'can_manage_topics', False), 'play_btn'))
        lines.append(perm_line('إضافة مشرفين', getattr(p, 'can_promote_members', False), 'medal'))
        lines.append(f'\n{SEP}')
        perms_btns = types.InlineKeyboardMarkup(row_width=1)
        perms_display = [('تغيير معلومات المجموعة', getattr(p, 'can_change_info', False), 'cogwheel'), ('حذف رسائل', getattr(p, 'can_delete_messages', False), 'trash'), ('حظر اعضاء', getattr(p, 'can_restrict_members', False), 'ban_on'), ('دعوة اعضاء', getattr(p, 'can_invite_users', False), 'handshake'), ('تثبيت الرسائل', getattr(p, 'can_pin_messages', False), 'flag_in'), ('إدارة المكالمات', getattr(p, 'can_manage_video_chats', False), 'mic'), ('إدارة الستوريات', getattr(p, 'can_manage_topics', False), 'play_btn'), ('إضافة مشرفين', getattr(p, 'can_promote_members', False), 'medal')]
        for plabel, pval, picon in perms_display:
            tick = '✅' if pval else '❌'
            perms_btns.add(types.InlineKeyboardButton(text=f'{tick} {plabel}', callback_data='perm_noop', style='primary' if pval else 'danger', icon_custom_emoji_id=CE[picon]))
        reply_rich_text(msg, '\n'.join(lines), reply_markup=perms_btns, parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} خطأ: `{esc(str(e))}`', parse_mode='MarkdownV2')

@bot.callback_query_handler(func=lambda c: c.data in ('perm_noop',))
def cb_perm_noop(call):
    answer_callback_no_emoji(call.id)

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('رتبتي', 'رتبي'))
def cmd_my_rank(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """يعرض رتبة المستخدم في نظام الرتب المخصصة"""
    if not is_group(msg):
        return
    ranks = group_ranks.get(msg.chat.id, {})
    uid = msg.from_user.id
    name = esc(msg.from_user.first_name)
    lqab = member_titles.get((msg.chat.id, uid), '')
    my_ranks = [r for r, info in ranks.items() if uid in info.get('members', set())]
    lines = [f'{ce('medal')} *「 رتب {name} 」*', f'{SEP}']
    if lqab:
        lines.append(f'{ce('ribbon')} اللقب: *{esc(lqab)}*')
    if my_ranks:
        perm_labels = {k: lbl for k, lbl, _ in RANK_PERMISSIONS}
        lines.append(f'\n{ce('sparkles')} *الرتب المخصصة:*')
        for i, r in enumerate(my_ranks, 1):
            active_perms = [perm_labels[k] for k, v in ranks[r].get('perms', {}).items() if v and k in perm_labels]
            perms_txt = '، '.join((esc(p) for p in active_perms)) if active_perms else 'بلا صلاحيات بعد'
            lines.append(f'{ce('bolt')} *{i}\\-* {esc(r)} — {perms_txt}')
    else:
        lines.append(f'\n{ce('bulb')} ليس لديك رتب مخصصة بعد')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    lines.append(f'\n{SEP}')
    reply_rich_text(msg, '\n'.join(lines), parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('تعيين لقب '))
def cmd_set_title(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    title_text = msg.text.strip()[len('تعيين لقب '):].strip()
    if not title_text:
        reply_rich_text(msg, f'{ce('triangle')} اكتب اللقب بعد الأمر\\.', parse_mode='MarkdownV2')
        return
    if len(title_text) > 16:
        reply_rich_text(msg, f'{ce('triangle')} اللقب لازم يكون 16 حرف بالكتير\\.', parse_mode='MarkdownV2')
        return
    member_titles[msg.chat.id, t.id] = title_text
    try:
        bot.set_chat_administrator_custom_title(msg.chat.id, t.id, title_text)
    except Exception:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        pass
    reply_rich_text(msg, f'{ce('ribbon')} تم تعيين لقب *{esc(t.first_name)}*\n{ce('sparkles')} اللقب: *{esc(title_text)}*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('حذف لقب', 'إزالة لقب'))
def cmd_del_title(msg):
    if not require_group_admin(msg):
        return
    t = require_target(msg)
    if not t:
        return
    member_titles.pop((msg.chat.id, t.id), None)
    try:
        bot.set_chat_administrator_custom_title(msg.chat.id, t.id, '')
    except Exception:
        pass
    reply_rich_text(msg, f'{ce('check')} تم حذف لقب *{esc(t.first_name)}*\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'لقبي')
def cmd_my_title(msg):
    if not is_group(msg):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    lqab = member_titles.get((msg.chat.id, msg.from_user.id), '')
    name = esc(msg.from_user.first_name)
    if lqab:
        reply_rich_text(msg, f'{ce('ribbon')} *{name}*\n{ce('sparkles')} لقبك: *{esc(lqab)}*', parse_mode='MarkdownV2')
    else:
        reply_rich_text(msg, f'{ce('ribbon')} *{name}*\n{ce('bulb')} ليس لديك لقب بعد', parse_mode='MarkdownV2')
_admin_data_lock = threading.Lock()
_DEFAULT_DATA = lambda: {'groups': {}, 'users': [], 'force_channels': [], 'welcome_settings': {}, 'goodbye_settings': {}, 'captcha_settings': {}, 'assistant_session': None, 'assistant_phone': None, 'maintenance': False, 'banned_users': [], 'banned_groups': [], 'bot_identity': None, 'child_bots': [], 'fs_banner_photo': None, 'fs_banner_text': None, 'inline_replies': {}, 'muted_log': [], 'group_bans': [], 'group_kicks': [], 'group_replies': {}, 'group_ranks': {}, 'main_owners': [], 'owners': [], 'creators': [], 'admins': [], 'premium': [], 'official_link': None}

def _add_group_record(list_key, chat_id, user_id, name):

    def _upd(d):
        lst = d.setdefault(list_key, [])
        if not any((r['chat_id'] == chat_id and r['user_id'] == user_id for r in lst)):
            lst.append({'chat_id': chat_id, 'user_id': user_id, 'name': name})
    update_admin_data(_upd)

def _remove_group_record(list_key, chat_id, user_id):

    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    def _upd(d):
        lst = d.get(list_key, [])
        d[list_key] = [r for r in lst if not (r['chat_id'] == chat_id and r['user_id'] == user_id)]
    update_admin_data(_upd)

def _clear_all_muted(chat_id):
    """يفك الكتم عن كل المكتومين المسجّلين في الجروب ده ويمسحهم من السجل.
    يرجّع (عدد_تم_فكهم_بنجاح، قائمة_الفاشلين)."""
    dd = load_admin_data()
    recs = [r for r in dd.get('muted_log', []) if r.get('chat_id') == chat_id]
    done, failed = (0, [])
    for r in recs:
        try:
            bot.restrict_chat_member(chat_id, r['user_id'], can_send_messages=True, can_send_media_messages=True, can_send_other_messages=True, can_add_web_page_previews=True)
            done += 1
        except Exception as e:
            failed.append(r.get('name', str(r.get('user_id'))))
            log_err('_clear_all_muted', e)
        _remove_group_record('muted_log', chat_id, r['user_id'])
    return (done, failed)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _load_raw():
    """يقرأ الملف بدون lock — استخدمه من جوّا lock فقط."""
    if not os.path.exists(ADMIN_DATA_FILE):
        return _DEFAULT_DATA()
    try:
        with open(ADMIN_DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return _DEFAULT_DATA()

def _save_raw(d):
    """حفظ ذري بصلاحيات خاصة؛ يُستدعى من داخل القفل فقط."""
    path = os.path.abspath(ADMIN_DATA_FILE)
    os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
    tmp = f'{path}.tmp.{os.getpid()}.{threading.get_ident()}'
    try:
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 384)
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(d, f, ensure_ascii=False, indent=2)
            f.flush()
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            os.fsync(f.fileno())
        os.chmod(tmp, 384)
        os.replace(tmp, path)
        try:
            os.chmod(path, 384)
        except OSError:
            pass
    finally:
        try:
            if os.path.exists(tmp):
                os.remove(tmp)
        except OSError:
            pass

def load_admin_data():
    with _admin_data_lock:
        return _load_raw()

def save_admin_data(d):
    with _admin_data_lock:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        _save_raw(d)

def save_session_file(session_str: str, phone: str=''):
    """يحفظ الجلسة ذريًا وبصلاحيات خاصة."""
    try:
        data = {'assistant_session': session_str, 'assistant_phone': phone}
        path = os.path.abspath(SESSION_DATA_FILE)
        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)
        tmp = f'{path}.tmp.{os.getpid()}.{threading.get_ident()}'
        fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 384)
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp, 384)
        os.replace(tmp, path)
        os.chmod(path, 384)
        logger.info(f'✅ session_data.json saved ({len(session_str)} chars)')
    except Exception as ex:
        log_err('save_session_file', ex)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def send_session_file_to_chat(chat_id):
    """يبعت ملف session_data.json الجاهز للمطور عشان يقدر يحفظه ويرفعه/يبعته تاني لاستخدام نفس الجلسة على طول."""
    try:
        if os.path.exists(SESSION_DATA_FILE):
            with open(SESSION_DATA_FILE, 'rb') as f:
                send_rich_media_document(chat_id, f, caption=f'{ce('history')} *احتفظ بالملف ده — ابعته تاني هنا في أي وقت عشان تشغّل نفس جلسة المساعد فورًا من غير ما تسجّل دخول تاني\\.*', parse_mode='MarkdownV2')
    except Exception as ex:
        log_err('send_session_file_to_chat', ex)

def _try_restore_session_from_message(message):
    """يقرأ ملف session_data.json من رسالة (document) ويفعّله كجلسة مساعد.
    يرجع (True, None) لو نجح، أو (False, 'سبب الفشل') لو فشل."""
    if not message.document:
        return (False, 'ابعت الملف كـ document وليس كنص')
    filename = message.document.file_name or ''
    if not filename.lower().endswith('.json'):
        return (False, 'الملف لازم يكون بصيغة .json')
    try:
        file_info = bot.get_file(message.document.file_id)
        raw = bot.download_file(file_info.file_path)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if len(raw) > 2 * 1024 * 1024:
            return (False, 'حجم الملف كبير جدًا')
        sdata = json.loads(raw.decode('utf-8'))
        session_str = sdata.get('assistant_session')
        phone = sdata.get('assistant_phone', '')
        if not session_str:
            return (False, 'الملف لا يحتوي على جلسة مساعد صالحة')
        d = load_admin_data()
        d['assistant_session'] = session_str
        d['assistant_phone'] = phone
        save_admin_data(d)
        save_session_file(session_str, phone)
        reset_assistant_runtime()
        return (True, None)
    except Exception as ex:
        log_err('_try_restore_session_from_message', ex)
        return (False, str(ex))

@bot.message_handler(func=lambda m: m.chat.type == 'private' and m.from_user and is_developer(m.from_user.id) and (m.from_user.id not in ADMIN_STATE) and m.document and (m.document.file_name or '').lower().endswith('.json'), content_types=['document'])
def handle_dropped_session_file(message):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """يسمح للمطور إنه يبعت ملف session_data.json في أي وقت (من غير ما يدخل قايمة
    حساب المساعد أصلاً) وهيتفعّل على طول لو الملف صالح."""
    log_cmd(message, '[dropped_session_file]')
    ok, err = _try_restore_session_from_message(message)
    if ok:
        reply_rich_text(message, f'\n{ce('check')} *تم استعادة جلسة المساعد من الملف بنجاح\\!* {ce('robot')}\n\n{ce('bolt')} *الحساب المساعد جاهز لتشغيل الأغاني في الاتصال*\n', parse_mode='MarkdownV2')
    else:
        reply_rich_text(message, f'{ce('ban_on')} *الملف مش ملف جلسة صالح:* `{esc(err)}`', parse_mode='MarkdownV2')

def load_session_file_on_startup():
    """
    يُشغَّل عند بدء البوت — لو لقى session_data.json يحمّل السيشن
    أوتوماتيك بدون ما تربط تاني.
    """
    if not os.path.exists(SESSION_DATA_FILE):
        return
    try:
        with open(SESSION_DATA_FILE, 'r', encoding='utf-8') as f:
            sdata = json.load(f)
        session_str = sdata.get('assistant_session', '')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        phone = sdata.get('assistant_phone', '')
        if not session_str:
            return
        with _admin_data_lock:
            d = _load_raw()
            if not d.get('assistant_session'):
                d['assistant_session'] = session_str
                d['assistant_phone'] = phone
                _save_raw(d)
                logger.info(f'✅ Session loaded from session_data.json (phone: {phone})')
            else:
                logger.info('ℹ️ Session already in admin_data — skipped session_data.json')
    except Exception as ex:
        log_err('load_session_file_on_startup', ex)

def apply_bot_identity_on_startup():
    """يطبّق هوية البوت (الاسم/الصورة/المطور/الروابط) المحفوظة من معالج التنصيب،
    لو موجودة، فوق القيم الافتراضية في إعدادات البوت."""
    global OFFICIAL_BOT_USERNAME, DEVELOPER_USERNAME, DEVELOPER_URL
    global SOURCE_CHANNEL_URL, BUY_BOT_URL, WELCOME_IMAGE_URL, BOT_DISPLAY_NAME
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        d = load_admin_data()
        ident = d.get('bot_identity')
        if not ident:
            return
        BOT_DISPLAY_NAME = ident.get('name') or BOT_DISPLAY_NAME
        DEVELOPER_USERNAME = ident.get('developer') or DEVELOPER_USERNAME
        DEVELOPER_URL = _normalize_tg_username_url(ident.get('developer_url') or DEVELOPER_USERNAME, DEVELOPER_URL)
        SOURCE_CHANNEL_URL = ident.get('channel') or SOURCE_CHANNEL_URL
        BUY_BOT_URL = ident.get('buy_link') or BUY_BOT_URL
        WELCOME_IMAGE_URL = ident.get('photo') or WELCOME_IMAGE_URL
        logger.info(f'✅ هوية البوت المخصّصة تم تحميلها: {BOT_DISPLAY_NAME}')
    except Exception as ex:
        log_err('apply_bot_identity_on_startup', ex)

def load_group_replies_on_startup():
    """يحمّل الردود العادية (اضف رد عام/متعدد/مميز) من admin_panel_data.json
    عند تشغيل البوت — قبل كده كانت متخزنة في الذاكرة بس (group_replies={})
    فبتتمسح كل ما البوت يتقفل ويشتغل تاني."""
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        saved = load_admin_data().get('group_replies', {})
        for chat_id_str, replies in saved.items():
            try:
                group_replies[int(chat_id_str)] = replies
            except (TypeError, ValueError):
                continue
        if saved:
            logger.info(f'✅ تم تحميل الردود العادية المحفوظة لـ {len(saved)} جروب')
    except Exception as ex:
        log_err('load_group_replies_on_startup', ex)

def _persist_group_replies(chat_id):
    """يحفظ نسخة من ردود الجروب ده (group_replies[chat_id]) في
    admin_panel_data.json عشان تفضل موجودة بعد أي إعادة تشغيل للبوت."""

    def _upd(d):
        d.setdefault('group_replies', {})[str(chat_id)] = group_replies.get(chat_id, {})
    update_admin_data(_upd)

def update_admin_data(fn):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """يحمّل، يعدّل، يحفظ — كله جوّا lock واحد بدون deadlock."""
    with _admin_data_lock:
        d = _load_raw()
        fn(d)
        _save_raw(d)

def _persist_group_feature_settings():

    def _save(d):
        d['welcome_settings'] = {str(k): v for k, v in welcome_settings.items()}
        d['goodbye_settings'] = {str(k): v for k, v in goodbye_settings.items()}
        d['captcha_settings'] = {str(k): bool(v) for k, v in captcha_settings.items()}
    update_admin_data(_save)

def _load_group_feature_settings():
    try:
        d = load_admin_data()
        welcome_settings.update({int(k): v for k, v in d.get('welcome_settings', {}).items()})
        goodbye_settings.update({int(k): v for k, v in d.get('goodbye_settings', {}).items()})
        captcha_settings.update({int(k): bool(v) for k, v in d.get('captcha_settings', {}).items()})
    except Exception as exc:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        log_err('load_group_feature_settings', exc)
ADMIN_STATE = {}
CHILD_BOTS = {}
CHILD_DATA_DIR = os.path.join(BASE_DIR, 'child_bots_data')

def launch_child_bot(token, identity, installer_uid, persist=True):
    """يتحقق من التوكن، ويشغّل عملية مستقلة بالكامل (نسخة طبق الأصل من هذا
    الملف نفسه) بهوية وبيانات خاصة بالبوت الفرعي."""
    if token in CHILD_BOTS:
        info = CHILD_BOTS[token]
        if info['proc'].poll() is None:
            test_bot = telebot.TeleBot(token)
            return test_bot.get_me()
        CHILD_BOTS.pop(token, None)
    test_bot = telebot.TeleBot(token)
    me = test_bot.get_me()
    os.makedirs(CHILD_DATA_DIR, exist_ok=True)
    bot_id = token.split(':')[0]
    config_path = os.path.join(CHILD_DATA_DIR, f'{bot_id}_config.json')
    admin_data_file = os.path.join(CHILD_DATA_DIR, f'{bot_id}_admin_panel_data.json')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    session_data_file = os.path.join(CHILD_DATA_DIR, f'{bot_id}_session_data.json')
    developer_ids = [int(installer_uid)] if int(installer_uid or 0) > 0 else []
    child_config = {'token': token, 'developer_ids': developer_ids, 'admin_data_file': admin_data_file, 'session_data_file': session_data_file, 'api_id': identity.get('api_id') or 0, 'api_hash': identity.get('api_hash') or '', 'bot_identity': {'name': identity.get('name'), 'dev_name': identity.get('dev_name'), 'developer': identity.get('developer'), 'channel': identity.get('channel'), 'buy_link': identity.get('buy_link'), 'photo': identity.get('card_photo'), 'dev_photo': identity.get('dev_photo')}}
    fd = os.open(config_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 384)
    with os.fdopen(fd, 'w', encoding='utf-8') as f:
        json.dump(child_config, f, ensure_ascii=False, indent=2)
    os.chmod(config_path, 384)
    if not os.path.exists(admin_data_file):
        seed = _DEFAULT_DATA()
        seed['bot_identity'] = child_config['bot_identity']
        fd = os.open(admin_data_file, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 384)
        with os.fdopen(fd, 'w', encoding='utf-8') as f:
            json.dump(seed, f, ensure_ascii=False, indent=2)
        os.chmod(admin_data_file, 384)
    env = {k: v for k, v in os.environ.items() if k in {'PATH', 'HOME', 'LANG', 'LC_ALL', 'TMPDIR', 'PYTHONPATH', 'PYTHONUNBUFFERED'}}
    env['TELEGRAM_TOKEN'] = token
    env['CHILD_CONFIG_FILE'] = config_path
    proc = subprocess.Popen([sys.executable, os.path.abspath(__file__)], env=env)
    CHILD_BOTS[token] = {'proc': proc, 'identity': identity, 'username': me.username, 'config_path': config_path}
    if persist:

        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        def _save(d):
            lst = d.setdefault('child_bots', [])
            lst = [b for b in lst if b.get('token') != token]
            lst.append({'token': token, 'identity': identity, 'installer_uid': installer_uid})
            d['child_bots'] = lst
        update_admin_data(_save)
    return me

def stop_child_bot(token):
    info = CHILD_BOTS.pop(token, None)
    if info:
        try:
            info['proc'].terminate()
            info['proc'].wait(timeout=10)
        except Exception:
            try:
                info['proc'].kill()
            except Exception:
                pass

    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    def _save(d):
        d['child_bots'] = [b for b in d.get('child_bots', []) if b.get('token') != token]
    update_admin_data(_save)
    return info is not None

def relaunch_saved_child_bots():
    """يعيد تشغيل كل البوتات الفرعية المحفوظة عند إقلاع البوت الرئيسي."""
    d = load_admin_data()
    for entry in d.get('child_bots', []):
        try:
            launch_child_bot(entry['token'], entry.get('identity', {}), entry.get('installer_uid') or (DEVELOPER_IDS[0] if DEVELOPER_IDS else 0), persist=False)
            logger.info(f'✅ تم إعادة تشغيل بوت فرعي: {entry.get('identity', {}).get('name', '?')}')
        except Exception as e:
            log_err('relaunch_saved_child_bots', e)

def check_force_sub(user_id):
    """يتحقق من عضوية المستخدم، ويميز بين عدم الاشتراك وخطأ صلاحيات البوت."""
    d = load_admin_data()
    chans = [c for c in d.get('force_channels', []) if c.get('username') or c.get('chat_id')]
    if not chans:
        return (True, [])
    missing = []
    for channel in chans:
        target = channel.get('username') or channel.get('chat_id')
        try:
            member = bot.get_chat_member(target, int(user_id))
            status = getattr(member, 'status', '')
            is_member = getattr(member, 'is_member', None)
            if status in ('creator', 'administrator', 'member'):
                continue
            if status == 'restricted' and is_member is True:
                continue
            if status in ('left', 'kicked', 'banned', 'restricted'):
                missing.append(channel)
                continue
            # حالة غير معروفة: لا نعتبرها اشتراكًا ناجحًا.
            missing.append(channel)
        except Exception as e:
            item = dict(channel)
            item['_check_error'] = str(e)
            missing.append(item)
            log_err('check_force_sub', e)
    return (len(missing) == 0, missing)

FORCE_SUB_WALL_MESSAGES = {}

def force_sub_wall(msg, user_id=None):
    user_id = int(user_id or (msg.from_user.id if msg.from_user else 0))
    key = (msg.chat.id, user_id)
    ok, missing = check_force_sub(user_id)
    previous_id = FORCE_SUB_WALL_MESSAGES.get(key)
    if ok:
        if previous_id:
            try:
                bot.delete_message(msg.chat.id, previous_id)
            except Exception:
                pass
            FORCE_SUB_WALL_MESSAGES.pop(key, None)
        return False
    # Keep one subscription wall per user; do not resend it on every private message.
    if previous_id:
        return True
    d = load_admin_data()
    check_errors = [c for c in missing if c.get('_check_error')]
    mk = types.InlineKeyboardMarkup(row_width=1)
    for c in d.get('force_channels', []):
        if c.get('username'):
            url = f'https://t.me/{c['username'].lstrip('@')}'
        elif c.get('chat_id'):
            try:
                url = bot.export_chat_invite_link(c['chat_id'])
            except Exception:
                url = c.get('url', 'https://t.me')
        else:
            url = c.get('url', 'https://t.me')
        if url:
            mk.row(types.InlineKeyboardButton(text='Join Channel', url=url))
    mk.row(types.InlineKeyboardButton(text='تحقق من الاشتراك', callback_data='fs_recheck', icon_custom_emoji_id=CE['verify_person']))
    custom_text = d.get('fs_banner_text')
    if check_errors:
        txt = '⚠️ تعذر التحقق من الاشتراك في إحدى القنوات. على المطور إضافة البوت مشرفًا بالقناة والتأكد من صحة يوزرها أو آيديها، ثم إعادة المحاولة.'
        parse_mode = None
    elif custom_text:
        txt = custom_text
        parse_mode = 'HTML'
    else:
        txt = '*__يجب عليك الانضمام إلى قناة البوت__*'
        parse_mode = 'MarkdownV2'
    try:
        banner = d.get('fs_banner_photo')
        if banner:
            sent = send_rich_media_photo(msg.chat.id, banner, caption=txt, reply_markup=mk, parse_mode=parse_mode)
        else:
            sent = send_rich_text(msg.chat.id, txt, reply_markup=mk, parse_mode=parse_mode)
        if sent and getattr(sent, 'message_id', None):
            FORCE_SUB_WALL_MESSAGES[key] = sent.message_id
    except Exception as e:
        log_err('force_sub_wall', e)
    return True

@bot.callback_query_handler(func=lambda c: c.data == 'fs_recheck')
def cb_fs_recheck(call):
    ok, missing = check_force_sub(call.from_user.id)
    if ok:
        answer_callback_no_emoji(call.id, 'تم التحقق! يمكنك استخدام البوت الآن.', show_alert=True)
        FORCE_SUB_WALL_MESSAGES.pop((call.message.chat.id, call.from_user.id), None)
        try:
            bot.delete_message(call.message.chat.id, call.message.message_id)
        except Exception:
            pass
    else:
        check_errors = [c for c in missing if c.get('_check_error')]
        if check_errors:
            answer_callback_no_emoji(call.id, 'تعذر فحص القناة. يجب أن يكون البوت مشرفًا بالقناة وأن يكون اليوزر أو الآيدي صحيحًا.', show_alert=True)
        else:
            names = ', '.join((c.get('title', c.get('username', '')) for c in missing))
            answer_callback_no_emoji(call.id, f'لسه محتاج تشترك في: {names}', show_alert=True)
ADMIN_PANEL_TEXT = f'\n{ce('bolt')} *《 لـوحـة تـحـكـم الأدمـن 》* {ce('bolt')}\n\n{ce('eyes')} *مرحباً بك في مركز التحكم الكامل للبوت*\n{ce('target')} *اختار قسم من الأزرار تحت عشان تبدأ*\n'

def admin_panel_markup():
    """لوحة مختصرة: الوظائف التشغيلية والحماية والإحصائيات فقط."""
    mk = types.InlineKeyboardMarkup(row_width=1)

    def _b(text, cb, style, key):
        return types.InlineKeyboardButton(text=text, callback_data=cb, style=style, icon_custom_emoji_id=CE[key])
    mk.row(_b('إذاعة للجميع', 'adm_bcast_all', 'danger', 'pack_notify_1'))
    mk.row(_b('إذاعة لكل الجروبات', 'adm_bcast_groups', 'danger', 'pack_notify_1'))
    mk.row(_b('الاشتراك الإجباري', 'adm_forcesub', 'primary', 'lock2'))
    mk.row(_b('المستخدمون المحظورون', 'adm_ban_user', 'primary', 'pack_shield_1'))
    mk.row(_b('حظر جروب', 'adm_banned_groups_list', 'danger', 'pack_shield_1'))
    mk.row(_b('الجروبات والإحصائيات', 'adm_groups_list', 'success', 'pack_group_1'))
    mk.row(_b('سجل الأخطاء', 'adm_error_log', 'success', 'history'))
    mk.row(_b('حساب المساعد', 'adm_assistant', 'primary', 'pack_robot'))
    mk.row(_b('فحص صحة النظام', 'adm_health_check', 'primary', 'pack_bolt'))
    mk.row(_b('صورة البوت', 'adm_bot_photo', 'success', 'ribbon'))
    mk.row(_b('إغلاق اللوحة', 'adm_close', 'success', 'check'))
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return mk

def admin_panel_markup_dict():
    return admin_panel_markup()

@bot.message_handler(commands=['admin'])
def cmd_admin_panel(message):
    if message.chat.type != 'private':
        reply_rich_text(message, 'استخدم لوحة الإدارة في الخاص فقط.')
        return
    log_cmd(message, '[/admin]')
    if not is_developer(message.from_user.id):
        reply_rich_text(message, f'{ce('ban_on')} *هذا الأمر للمطور فقط\\!*', parse_mode='MarkdownV2')
        return
    ADMIN_STATE.pop(message.from_user.id, None)
    send_rich_text(message.chat.id, ADMIN_PANEL_TEXT, reply_markup=admin_panel_markup(), parse_mode='MarkdownV2')

def force_sub_markup():
    mk = types.InlineKeyboardMarkup()
    mk.row(types.InlineKeyboardButton(text='إضافة قناة جديدة', callback_data='adm_fs_add', style='danger', icon_custom_emoji_id=CE['lock2']))
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    mk.row(types.InlineKeyboardButton(text='عرض القنوات الحالية', callback_data='adm_fs_list', style='primary', icon_custom_emoji_id=CE['eyes']))
    mk.row(types.InlineKeyboardButton(text='حذف قناة', callback_data='adm_fs_remove', style='danger', icon_custom_emoji_id=CE['trash']))
    mk.row(types.InlineKeyboardButton(text='رجوع', callback_data='adm_back', style='success', icon_custom_emoji_id=CE['redx']))
    return mk

def groups_list_text():
    d = load_admin_data()
    SEP2 = '─' * 10
    if not d['groups']:
        return f'\n{ce('globe')} *《 الجروبات المضافة 》*\n\n{ce('warn')} *لا يوجد جروبات مسجّلة لحد الآن\\!*\n'
    lines = ['', f'{ce('globe')} *《 الجروبات المضافة 》* — *{len(d['groups'])} جروب*', '']
    for cid, info in d['groups'].items():
        title = esc(info.get('title', 'بدون اسم'))
        link = info.get('link')
        if link:
            lines.append(f'{ce('star_o')} *{title}*\n{ce('finger')} [فتح الجروب]({link})')
        else:
            lines.append(f'{ce('star_o')} *{title}*\n{ce('check')} `{esc(cid)}`')
        lines.append(SEP2)
    lines.append('')
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return '\n'.join(lines)

@bot.callback_query_handler(func=lambda c: c.data.startswith('stopbot_'))
def handle_stop_child_bot(call):
    uid = call.from_user.id
    if not call.message or call.message.chat.type != 'private':
        answer_callback_no_emoji(call.id, 'هذه العملية متاحة في الخاص فقط.', show_alert=True)
        return
    log_cb(call, '[stop_child_bot]')
    if not is_developer(uid):
        answer_callback_no_emoji(call.id, '🚫 للمطور فقط!', show_alert=True)
        return
    prefix = call.data[len('stopbot_'):]
    matched = next((t for t in list(CHILD_BOTS.keys()) if t.startswith(prefix)), None)
    if matched and stop_child_bot(matched):
        answer_callback_no_emoji(call.id, '✅ تم إيقاف البوت الفرعي وحذفه نهائياً', show_alert=True)
    else:
        answer_callback_no_emoji(call.id, '❗ البوت غير موجود أو متوقف بالفعل', show_alert=True)
    try:
        edit_rich_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    except Exception:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        pass

@bot.callback_query_handler(func=lambda c: c.data in ('setup_confirm_yes', 'setup_confirm_no'))
def handle_setup_confirm(call):
    uid = call.from_user.id
    if not call.message or call.message.chat.type != 'private':
        answer_callback_no_emoji(call.id, 'هذه العملية متاحة في الخاص فقط.', show_alert=True)
        return
    log_cb(call, '[bot_setup_confirm]')
    if not is_developer(uid):
        answer_callback_no_emoji(call.id, '🚫 للمطور فقط!', show_alert=True)
        return
    answer_callback_no_emoji(call.id)
    state = ADMIN_STATE.get(uid)
    if not state or state.get('action') != 'setup_confirm':
        try:
            send_rich_text(call.message.chat.id, f'{ce('warn')} *الجلسة منتهية، ابدأ المعالج من جديد\\.*', parse_mode='MarkdownV2')
        except Exception:
            pass
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if call.data == 'setup_confirm_no':
        ADMIN_STATE.pop(uid, None)
        try:
            send_rich_text(call.message.chat.id, f'{ce('redx')} *تم إلغاء عملية تنصيب الهوية، ولم يتم تغيير أي شيء\\.*', parse_mode='MarkdownV2')
        except Exception:
            pass
        return
    ident = state.get('identity', {})
    token = ident.get('token')
    ADMIN_STATE.pop(uid, None)
    if not token:
        try:
            send_rich_text(call.message.chat.id, f'{ce('ban_on')} *خطأ — لا يوجد توكن محفوظ، ابدأ المعالج من جديد\\.*', parse_mode='MarkdownV2')
        except Exception:
            pass
        return
    try:
        me = launch_child_bot(token, ident, uid, persist=True)
    except Exception as e:
        log_err('launch_child_bot', e)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            send_rich_text(call.message.chat.id, f'\n{ce('ban_on')} *فشل تشغيل البوت الجديد\\!*\n\n{ce('warn')} *السبب:* `{esc(str(e))}`\n', parse_mode='MarkdownV2')
        except Exception:
            pass
        return
    try:
        send_rich_text(call.message.chat.id, f'\n{ce('party')} *تم تنصيب وتشغيل البوت بنجاح\\!*\n\n{ce('robot')} *@{esc(me.username)} شغّال دلوقتي ويرد على* `/start`\n{ce('bulb')} *تقدر تشوفه وتوقفه وقتما تريد من زر 《البوتات المنصّبة》*\n', parse_mode='MarkdownV2')
    except Exception:
        pass

@bot.callback_query_handler(func=lambda c: c.data.startswith('adm_'))
def handle_admin_panel(call):
    global WELCOME_IMAGE_URL
    uid = call.from_user.id
    if not call.message or call.message.chat.type != 'private':
        answer_callback_no_emoji(call.id, 'لوحة الإدارة تعمل في الخاص فقط.', show_alert=True)
        return
    log_cb(call, '[adm_panel]')
    if not is_developer(uid):
        log_err('handle_admin_panel', f'UNAUTHORIZED uid={uid}')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        answer_callback_no_emoji(call.id, '🚫 للمطور فقط!', show_alert=True)
        return
    answer_callback_no_emoji(call.id)
    cid, mid = (call.message.chat.id, call.message.message_id)
    d = call.data
    if d == 'adm_bot_setup':
        ADMIN_STATE[uid] = {'action': 'setup_token', 'identity': {}}
        safe_edit(cid, mid, f'\n{ce('rocket')} *《 معالج تنصيب بوت جديد 》*\n\n{ce('eyes')} *هنجمّع منك كل بيانات البوت الجديد خطوة بخطوة*\n{ce('lock2')} *الخطوة الأولى — ابعت توكن البوت الجديد من* @BotFather\n', None)
        return
    if d == 'adm_installed_bots':
        if not CHILD_BOTS:
            txt = f'\n{ce('gamepad')} *《 البوتات المنصّبة 》*\n\n{ce('warn')} *لا يوجد بوتات فرعية منصّبة لحد الآن\\.*\n{ce('bulb')} *استخدم زر تنصيب بوت جديد بالتوكن فوق*\n'
            mk2 = types.InlineKeyboardMarkup()
            mk2.row(types.InlineKeyboardButton(text='رجوع', callback_data='adm_back', style='success', icon_custom_emoji_id=CE['redx']))
            safe_edit(cid, mid, txt, mk2)
            return
        lines = ['', f'{ce('gamepad')} *《 البوتات المنصّبة 》* — *{len(CHILD_BOTS)} بوت*', '']
        mk2 = types.InlineKeyboardMarkup()
        for token, info in CHILD_BOTS.items():
            name = esc(info['identity'].get('name') or info.get('username', '?'))
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            lines.append(f'{ce('robot')} *{name}* — @{esc(info.get('username', '?'))}')
            mk2.row(types.InlineKeyboardButton(text=f'إيقاف {info.get('username', '?')}', callback_data=f'stopbot_{token[:15]}', style='danger', icon_custom_emoji_id=CE['trash']))
        lines.append('')
        mk2.row(types.InlineKeyboardButton(text='رجوع', callback_data='adm_back', style='success', icon_custom_emoji_id=CE['redx']))
        safe_edit(cid, mid, '\n'.join(lines), mk2)
        return
    if d == 'adm_bot_photo':
        dd = load_admin_data()
        has_photo = bool(WELCOME_IMAGE_URL)
        status = f'{ce('check')} *محددة حاليًا*' if has_photo else f'{ce('warn')} *مفيش صورة محددة دلوقتي*'
        ADMIN_STATE[uid] = {'action': 'set_bot_photo'}
        txt = f'\n{ce('ribbon')} *《 صورة البوت 》*\n\n{status}\n{ce('tape')} *ابعت الصورة اللي عايزها تظهر*\n{ce('bulb')} *هتظهر فوق رسالة الترحيب \\(/start\\) وفوق رد أمر 《السورس》*\n'
        mk2 = types.InlineKeyboardMarkup()
        if has_photo:
            mk2.row(dbtn('حذف الصورة الحالية', 'trash', callback_data='adm_bot_photo_clear'))
        mk2.row(types.InlineKeyboardButton(text='رجوع', callback_data='adm_back', style='success', icon_custom_emoji_id=CE['redx']))
        safe_edit(cid, mid, txt, mk2)
        return
    if d == 'adm_bot_photo_clear':
        WELCOME_IMAGE_URL = ''

        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        def _clear_photo(dd):
            ident = dd.get('bot_identity') or {}
            ident['photo'] = ''
            dd['bot_identity'] = ident
        update_admin_data(_clear_photo)
        answer_callback_no_emoji(call.id, '✅ تم حذف صورة البوت')
        call.data = 'adm_bot_photo'
        return handle_admin_panel(call)
    if d == 'adm_health_check':
        dd = load_admin_data()
        try:
            me = bot.get_me()
            api_ok = f'{ce('check')} *متصل* — @{esc(me.username)}'
        except Exception:
            api_ok = f'{ce('ban_on')} *غير متصل*'
        assistant_ok = f'{ce('check')} *مفعّل*' if dd.get('assistant_session') else f'{ce('warn')} *غير مفعّل*'
        maint_ok = f'{ce('ban_on')} *مفعّل*' if dd.get('maintenance') else f'{ce('check')} *مطفي*'
        txt = f'\n{ce('lightning')} *《 فحص صحة النظام 》*\n\n{ce('shield')} *اتصال البوت بتيليجرام:* {api_ok}\n{ce('mic2')} *الحساب المساعد:* {assistant_ok}\n{ce('gear')} *وضع الصيانة:* {maint_ok}\n{ce('robot')} *البوتات الفرعية النشطة:* {len(CHILD_BOTS)}\n{ce('globe')} *عدد الجروبات:* {len(dd.get('groups', {}))}\n{ce('eyes')} *عدد المستخدمين:* {len(dd.get('users', []))}\n'
        mk2 = types.InlineKeyboardMarkup()
        mk2.row(types.InlineKeyboardButton(text='رجوع', callback_data='adm_back', style='success', icon_custom_emoji_id=CE['redx']))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        safe_edit(cid, mid, txt, mk2)
        return
    if d == 'adm_export_data':
        try:
            d_data = load_admin_data()
            export_path = '/tmp/bot_data_export.json'
            with open(export_path, 'w', encoding='utf-8') as f:
                json.dump(d_data, f, ensure_ascii=False, indent=2)
            with open(export_path, 'rb') as f:
                send_rich_media_document(cid, f, caption=f'{ce('tape')} *تصدير كامل لبيانات البوت \\(جروبات/يوزرز/إعدادات\\)*', parse_mode='MarkdownV2')
        except Exception as e:
            log_err('adm_export_data', e)
            send_rich_text(cid, f'{ce('ban_on')} *فشل التصدير\\!*', parse_mode='MarkdownV2')
        return
    if d == 'adm_ban_group':
        ADMIN_STATE[uid] = {'action': 'ban_group'}
        safe_edit(cid, mid, f'\n{ce('ban_on')} *《 حظر جروب 》*\n\n{ce('sparkles')} *ابعت آيدي الجروب اللي عايز تحظره:*\n`-1001234567890`\n{ce('bulb')} *البوت هيسيب الجروب فورًا ومش هيقدر يشتغل فيه تاني لحد ما تفك الحظر\\.*\n', back_btn())
        return
    if d == 'adm_unban_group':
        ADMIN_STATE[uid] = {'action': 'unban_group'}
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        safe_edit(cid, mid, f'\n{ce('ban_off')} *《 فك حظر جروب 》*\n\n{ce('sparkles')} *ابعت آيدي الجروب اللي عايز تفك حظره:*\n`-1001234567890`\n', back_btn())
        return
    if d == 'adm_banned_groups_list':
        dd = load_admin_data()
        banned = dd.get('banned_groups', [])
        if not banned:
            txt = f'\n{ce('ban_on')} *《 الجروبات المحظورة 》*\n\n{ce('check')} *لا يوجد جروبات محظورة حاليًا\\.*\n'
        else:
            lines = ['', f'{ce('ban_on')} *《 الجروبات المحظورة 》* — *{len(banned)} جروب*', '']
            for gid in banned:
                lines.append(f'`{esc(str(gid))}`')
            lines.append('')
            txt = '\n'.join(lines)
        mk2 = types.InlineKeyboardMarkup()
        mk2.row(dbtn('حظر جروب', 'ban_on', callback_data='adm_ban_group'))
        mk2.row(gbtn('فك حظر جروب', 'ban_off', callback_data='adm_unban_group'))
        mk2.row(dbtn('رجوع', 'redx', callback_data='adm_back', style='success'))
        safe_edit(cid, mid, txt, mk2)
        return
    if d == 'adm_quick_ideas':
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        txt = f'\n{ce('target')} *《 أفكار وأدوات سريعة 》*\n\n{ce('graph')} *تابع نمو المستخدمين والجروبات من زر الإحصائيات*\n{ce('robot')} *التحدث الذكي بالـ AI يشتغل تلقائي في الجروبات المفعّلة*\n{ce('rocket')} *استخدم معالج تنصيب بوت جديد لتشغيل بوتات فرعية بهويتها الخاصة*\n{ce('lightning')} *تابع صحة النظام والاتصال من زر فحص صحة النظام*\n{ce('tape')} *صدّر بيانات البوت بشكل دوري كنسخة احتياطية*\n'
        mk2 = types.InlineKeyboardMarkup()
        mk2.row(types.InlineKeyboardButton(text='رجوع', callback_data='adm_back', style='success', icon_custom_emoji_id=CE['redx']))
        safe_edit(cid, mid, txt, mk2)
        return
    if d == 'adm_close':
        try:
            bot.delete_message(cid, mid)
        except:
            pass
        return
    if d == 'adm_back':
        ADMIN_STATE.pop(uid, None)
        try:
            edit_rich_text(ADMIN_PANEL_TEXT, cid, mid, reply_markup=admin_panel_markup(), parse_mode='MarkdownV2')
        except Exception:
            pass
        return
    if d == 'adm_inline_reply_list':
        dd = load_admin_data()
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        by_chat = dd.get('inline_replies', {})
        total = sum((len(v) for v in by_chat.values()))
        if not total:
            txt = f'\n{ce('chat')} *《 الردود الإنلاين 》*\n\n{ce('warn')} *لا يوجد ردود إنلاين مضافة حاليًا\\.*\n'
        else:
            lines = ['', f'{ce('chat')} *《 الردود الإنلاين 》* — *{total} رد في {len(by_chat)} جروب*', '']
            for chat_id, replies in by_chat.items():
                if not replies:
                    continue
                lines.append(f'{ce('target')} *جروب* `{esc(chat_id)}`\\:')
                for trig in replies:
                    lines.append(f'  \\- `{esc(trig)}`')
            lines.append('')
            txt = '\n'.join(lines)
        safe_edit(cid, mid, txt, back_btn())
        return
    if d == 'adm_forcesub':
        txt = f'\n{ce('lock2')} *《 الاشتراك الإجباري 》* {ce('shield')}\n\n{ce('eyes')} *تحكم في القنوات المطلوب الاشتراك بيها قبل استخدام البوت*\n{ce('bolt')} *اختار عملية من الأزرار تحت:*\n'
        safe_edit(cid, mid, txt, force_sub_markup())
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if d == 'adm_fs_add':
        ADMIN_STATE[uid] = {'action': 'fs_add_link', 'btn': {}}
        safe_edit(cid, mid, f'\n{ce('hook')} *《 إضافة قناة اشتراك إجباري 》*\n\n{ce('lock2')} *لو قناة تليجرام محتاج اشتراك إجباري فيها ابعت يوزرها:* `@channel`\n{ce('globe')} *أو ابعت أي رابط عادي \\(يوتيوب/جروب/موقع\\) هيتحط كزرار عادي بس مش شرط للاشتراك:* `https://...`\n', back_btn('adm_forcesub'))
        return
    if d == 'adm_fs_list':
        dd = load_admin_data()
        chans = dd['force_channels']
        if not chans:
            txt = f'\n{ce('lock2')} *《 قنوات الاشتراك الإجباري 》*\n\n{ce('warn')} *لا يوجد قنوات مفعّلة حاليًا\\.*\n'
        else:
            lines = ['', f'{ce('lock2')} *《 قنوات الاشتراك الإجباري 》* — *{len(chans)} قناة*', '']
            for c in chans:
                ref = c.get('username') or c.get('url') or '—'
                kind = f'{ce('lock2')} قناة مُحقَّقة' if c.get('username') else f'{ce('finger')} رابط زرار'
                lines.append(f'{ce('shield')} *{esc(c.get('title', 'بدون اسم'))}* — {kind}\n{ce('finger')} `{esc(ref)}`')
                lines.append('─' * 10)
            lines.append('')
            txt = '\n'.join(lines)
        safe_edit(cid, mid, txt, back_btn('adm_forcesub'))
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if d == 'adm_fs_remove':
        ADMIN_STATE[uid] = {'action': 'fs_remove'}
        safe_edit(cid, mid, f'\n{ce('trash')} *《 حذف زرار 》*\n\n{ce('sparkles')} *ابعت يوزر القناة أو رابط الزرار اللي عايز تشيله:*\n`@channel` *أو* `https://...`\n', back_btn('adm_forcesub'))
        return
    if d == 'adm_bcast_all':
        ADMIN_STATE[uid] = {'action': 'bcast_all'}
        safe_edit(cid, mid, f'\n{ce('bolt')} *《 إذاعة للجميع 》* {ce('fire')}\n\n{ce('bell')} *ابعت الرسالة اللي عايز تذيعها*\n{ce('bulb')} *\\(نص أو صورة أو فيديو\\)*\n{ce('bolt')} *هتتبعت لكل المستخدمين فورًا*\n', back_btn())
        return
    if d == 'adm_bcast_groups':
        ADMIN_STATE[uid] = {'action': 'bcast_groups'}
        safe_edit(cid, mid, f'\n{ce('globe')} *《 إذاعة للجروبات 》* {ce('fire')}\n\n{ce('bell')} *ابعت الرسالة اللي عايز تذيعها*\n{ce('bulb')} *\\(نص أو صورة أو فيديو\\)*\n{ce('bolt')} *هتتبعت على كل الجروبات فورًا*\n', back_btn())
        return
    if d == 'adm_groups_list':
        safe_edit(cid, mid, groups_list_text(), back_btn())
        return
    if d == 'adm_users_count':
        dd = load_admin_data()
        u_count = len(dd['users'])
        g_count = len(dd['groups'])
        txt = f'\n{ce('eyes')} *《 المستخدمين والجروبات 》*\n\n{ce('person_add')} *المستخدمين:* *{u_count}* مستخدم\n{ce('globe')} *الجروبات:* *{g_count}* جروب\n'
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        safe_edit(cid, mid, txt, back_btn())
        return
    if d == 'adm_stats':
        dd = load_admin_data()
        u_count = len(dd['users'])
        g_count = len(dd['groups'])
        fs_count = len(dd.get('force_channels', []))
        has_session = bool(dd.get('assistant_session'))
        txt = f'\n{ce('graph')} *《 إحصائيات البوت 》*\n\n{ce('person_add')} *المستخدمين:* *{u_count}*\n{ce('globe')} *الجروبات:* *{g_count}*\n{ce('lock2')} *قنوات الاشتراك الإجباري:* *{fs_count}*\n{ce('robot')} *الحساب المساعد:* *{('متصل' if has_session else 'غير متصل')}*\n'
        safe_edit(cid, mid, txt, back_btn())
        return
    if d == 'adm_bcast_voice':
        ADMIN_STATE[uid] = {'action': 'bcast_voice'}
        safe_edit(cid, mid, f'\n{ce('mic2')} *《 إذاعة صوتية للجروبات 》* {ce('fire')}\n\n{ce('bell')} *ابعت ملف صوتي أو voice note*\n{ce('bolt')} *هيتبعت على كل الجروبات*\n', back_btn())
        return
    if d == 'adm_assistant':
        dd = load_admin_data()
        g_ok = bool(dd.get('assistant_session'))
        c_ok = bool(dd.get('assistant2_session'))
        g_phone = esc(dd.get('assistant_phone') or '—')
        c_phone = esc(dd.get('assistant2_phone') or '—')
        g_status = f'{ce('check')} الأول للكروبات: مسجل — `{g_phone}`' if g_ok else f'{ce('ban_on')} الأول للكروبات: غير مسجل'
        c_status = f'{ce('check')} الثاني للقنوات: مسجل — `{c_phone}`' if c_ok else f'{ce('ban_on')} الثاني للقنوات: غير مسجل'
        txt = f'\n{ce('robot')} *《 حسابات المساعد 》*\n\n{g_status}\n{c_status}\n\n{ce('bulb')} الأول للكروبات والثاني للقنوات. سجّل كل حساب بصورة مستقلة بالباركود.\n'
        mk2 = types.InlineKeyboardMarkup(row_width=1)
        mk2.row(types.InlineKeyboardButton(text='QR المساعد الأول — كروبات', callback_data='adm_assistant_qr'))
        mk2.row(types.InlineKeyboardButton(text='QR المساعد الثاني — قنوات', callback_data='adm_assistant2_qr'))
        mk2.row(types.InlineKeyboardButton(text='تسجيل الأول بالرقم والكود', callback_data='adm_assistant_phone'))
        mk2.row(types.InlineKeyboardButton(text='إدخال جلسة الأول', callback_data='adm_assistant_string'))
        mk2.row(dbtn('رجوع', 'redx', callback_data='adm_back', style='success'))
        safe_edit(cid, mid, txt, mk2)
        return
    if d == 'adm_assistant_phone':
        ADMIN_STATE[uid] = {'action': 'assistant_phone'}
        safe_edit(cid, mid, f'\n{ce('mail')} *ابعت رقم الهاتف بالصيغة الدولية:*\n`+201234567890`\n', back_btn('adm_assistant'))
        return
    if d == 'adm_assistant_qr':
        ADMIN_STATE[uid] = {'action': 'assistant_qr_pending'}
        safe_edit(cid, mid, f'\n{ce('history')} *جاري تجهيز باركود تسجيل الدخول...*\n{ce('bulb')} *امسح الباركود من تيليجرام ← الإعدادات ← الأجهزة ← ربط جهاز مكتبي.*\n', back_btn('adm_assistant'))
        threading.Thread(target=_assistant_qr_login_worker, args=(uid, cid), daemon=True).start()
        return
    if d == 'adm_assistant2_qr':
        ADMIN_STATE[uid] = {'action': 'assistant2_qr_pending'}
        safe_edit(cid, mid, f'\n{ce('history')} *جاري تجهيز باركود المساعد الثاني للقنوات...*\n{ce('bulb')} *امسحه من تيليجرام ← الإعدادات ← الأجهزة ← ربط جهاز مكتبي.*\n', back_btn('adm_assistant'))
        threading.Thread(target=_assistant_qr_login_worker, args=(uid, cid, 'channel'), daemon=True).start()
        return
    if d == 'adm_assistant_string':
        ADMIN_STATE[uid] = {'action': 'assistant_session_string'}
        safe_edit(cid, mid, f'\n{ce('lock2')} *ابعت كود الجلسة (String Session) كنص هنا.*\n{ce('warn')} *لا تشارك الجلسة مع أي شخص؛ فهي تتيح الدخول لحسابك.*\n', back_btn('adm_assistant'))
        return
    if d == 'adm_restore_session':
        ADMIN_STATE[uid] = {'action': 'assistant_session_string'}
        safe_edit(cid, mid, f'\n{ce('lock2')} *ابعت كود الجلسة كنص مباشرةً بدل إرسال ملف.*\n', back_btn('adm_assistant'))
        return
    if d == 'adm_youtube_cookies':
        ADMIN_STATE[uid] = {'action': 'youtube_cookies'}
        safe_edit(cid, mid, f'\n{ce('lock2')} *《 Cookies يوتيوب 》*\n\n{ce('tape')} *ابعت ملف Cookies بصيغة* `.txt`\n{ce('bulb')} *سيتم حفظه بشكل خاص واستخدامه تلقائيًا مع التحميل*\n{ce('warn')} *لا ترسل الملف لأي شخص آخر لأنه قد يحتوي على جلسة تسجيل دخول*\n', back_btn())
        return
    if d == 'adm_maintenance':
        dd = load_admin_data()
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        is_on = bool(dd.get('maintenance', False))
        status_txt = 'مفعّل 🔴' if is_on else 'متوقف 🟢'
        toggle_label = 'إيقاف الصيانة' if is_on else 'تفعيل الصيانة'
        toggle_style = 'success' if is_on else 'danger'
        toggle_key = 'check' if is_on else 'compass'
        txt = f'\n{ce('compass')} *《 وضع الصيانة 》*\n\n{ce('bolt')} *الحالة الحالية:* *{status_txt}*\n{ce('bulb')} *لو الصيانة مفعّلة، البوت هيرد على المستخدمين العاديين برسالة "البوت تحت الصيانة" ولن ينفّذ أي أمر، عدا المطور\\.*\n'
        mk = types.InlineKeyboardMarkup()
        mk.row(types.InlineKeyboardButton(text=toggle_label, callback_data='adm_maintenance_toggle', style=toggle_style, icon_custom_emoji_id=CE[toggle_key]))
        mk.row(dbtn('رجوع', 'redx', callback_data='adm_back'))
        safe_edit(cid, mid, txt, mk)
        return
    if d == 'adm_maintenance_toggle':

        def _toggle(dd):
            dd['maintenance'] = not bool(dd.get('maintenance', False))
        update_admin_data(_toggle)
        answer_callback_no_emoji(call.id, '✅ تم تحديث وضع الصيانة')
        call.data = 'adm_maintenance'
        return handle_admin_panel(call)
    if d == 'adm_ban_user':
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        ADMIN_STATE[uid] = {'action': 'ban_user'}
        safe_edit(cid, mid, f'\n{ce('ban_on')} *《 حظر مستخدم 》*\n\n{ce('sparkles')} *ابعت آيدي المستخدم اللي عايز تحظره:*\n`123456789`\n{ce('bulb')} *المستخدم المحظور لن يقدر يستخدم البوت إطلاقًا\\.*\n', back_btn())
        return
    if d == 'adm_unban_user':
        ADMIN_STATE[uid] = {'action': 'unban_user'}
        safe_edit(cid, mid, f'\n{ce('ban_off')} *《 فك حظر مستخدم 》*\n\n{ce('sparkles')} *ابعت آيدي المستخدم اللي عايز تفك حظره:*\n`123456789`\n', back_btn())
        return
    if d == 'adm_error_log':
        if not ERROR_LOG_BUFFER:
            txt = f'\n{ce('history')} *《 سجل الأخطاء 》*\n\n{ce('check')} *لا يوجد أي أخطاء مسجّلة حاليًا\\.*\n'
        else:
            lines = ['', f'{ce('history')} *《 آخر {len(ERROR_LOG_BUFFER)} خطأ 》*', '']
            for line in ERROR_LOG_BUFFER[-10:]:
                lines.append(f'`{esc(line[:120])}`')
                lines.append('─' * 8)
            lines.append('')
            txt = '\n'.join(lines)
        safe_edit(cid, mid, txt, back_btn())
        return
    if d == 'adm_clear_session':
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        mk = types.InlineKeyboardMarkup()
        mk.row(dbtn('تأكيد المسح', 'trash', callback_data='adm_clear_session_confirm'))
        mk.row(dbtn('رجوع', 'redx', callback_data='adm_back'))
        safe_edit(cid, mid, f'\n{ce('trash')} *《 مسح جلسة حساب المساعد 》*\n\n{ce('warn')} *هيتم قطع اتصال حساب المساعد ويلزم تسجيل دخول جديد\\.*\n', mk)
        return
    if d == 'adm_clear_session_confirm':

        def _clear(dd):
            dd['assistant_session'] = None
            dd['assistant_phone'] = None
        update_admin_data(_clear)
        try:
            if os.path.exists(SESSION_DATA_FILE):
                os.remove(SESSION_DATA_FILE)
        except Exception:
            pass
        reset_assistant_runtime()
        answer_callback_no_emoji(call.id, '✅ تم مسح الجلسة')
        safe_edit(cid, mid, f'\n{ce('check')} *تم مسح جلسة حساب المساعد بنجاح\\!*\n', back_btn())
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if d == 'adm_backup':
        try:
            dd = load_admin_data()
            backup_str = json.dumps(dd, ensure_ascii=False, indent=2)
            backup_bytes = backup_str.encode('utf-8')
            send_rich_media_document(cid, (f'backup_{time.strftime('%Y%m%d_%H%M%S')}.json', backup_bytes), caption=f'{ce('tape')} *نسخة احتياطية من بيانات البوت*', parse_mode='MarkdownV2')
            answer_callback_no_emoji(call.id, '✅ تم إرسال النسخة الاحتياطية')
        except Exception as ex:
            log_err('adm_backup', ex)
            answer_callback_no_emoji(call.id, '⚠️ حدث خطأ أثناء إنشاء النسخة', show_alert=True)
        return
    if d == 'adm_restart':
        mk = types.InlineKeyboardMarkup()
        mk.row(dbtn('تأكيد إعادة التشغيل', 'rocket', callback_data='adm_restart_confirm'))
        mk.row(dbtn('رجوع', 'redx', callback_data='adm_back'))
        safe_edit(cid, mid, f'\n{ce('rocket')} *《 إعادة تشغيل البوت 》*\n\n{ce('warn')} *هيتم إيقاف البوت وإعادة تشغيله من جديد\\.*\n', mk)
        return
    if d == 'adm_restart_confirm':
        try:
            answer_callback_no_emoji(call.id, '🚀 جاري إعادة التشغيل...')
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            safe_edit(cid, mid, f'{ce('rocket')} *جاري إعادة تشغيل البوت\\.\\.\\.*', None)
        except Exception:
            pass
        threading.Timer(1.0, lambda: os.execv(sys.executable, [sys.executable] + sys.argv)).start()
        return

class NeedsTwoFA(Exception):
    pass
_ASSISTANT_LOOP = None
_ASSISTANT_THREAD = None
_ASSISTANT_CLIENT = None
_ASSISTANT_CALLS = None
_ASSISTANT_READY = threading.Event()
_ASSISTANT_USER_ID = None
_ASSISTANT2_CLIENT = None
_ASSISTANT2_CALLS = None
_ASSISTANT2_READY = threading.Event()
_ASSISTANT2_USER_ID = None
_NOW_PLAYING = {}
_PLAY_LOCKS = {}

class AssistantBannedError(Exception):
    """يُرفع لما الحساب المساعد يكون محظور/مقيّد في الجروب ومحاولة فك الحظر التلقائي فشلت."""
    pass

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _assistant_loop_worker():
    """Thread مستقل شغال طول الوقت، عشان نقدر نبعتله مهام async من telebot (sync)."""
    global _ASSISTANT_LOOP
    _ASSISTANT_LOOP = asyncio.new_event_loop()
    asyncio.set_event_loop(_ASSISTANT_LOOP)
    _ASSISTANT_LOOP.run_forever()

def reset_assistant_runtime(slot='group'):
    """يقفل اتصال الحساب المساعد الحالي (لو شغال) عشان يرجع يتصل من جديد بالجلسة المحدّثة
    في admin_data.json — يُستخدم بعد استعادة جلسة من ملف أو مسحها."""
    global _ASSISTANT_CLIENT, _ASSISTANT_CALLS, _ASSISTANT2_CLIENT, _ASSISTANT2_CALLS
    if slot == 'channel':
        _ASSISTANT2_READY.clear()
        client = _ASSISTANT2_CLIENT
    else:
        _ASSISTANT_READY.clear()
        client = _ASSISTANT_CLIENT
    if client is not None and _ASSISTANT_LOOP is not None:

        async def _stop():
            try:
                await client.disconnect()
            except Exception:
                pass
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            asyncio.run_coroutine_threadsafe(_stop(), _ASSISTANT_LOOP).result(timeout=10)
        except Exception:
            pass
    if slot == 'channel':
        _ASSISTANT2_CLIENT = None
        _ASSISTANT2_CALLS = None
    else:
        _ASSISTANT_CLIENT = None
        _ASSISTANT_CALLS = None

def ensure_assistant_runtime(slot='group'):
    """يشغّل اللوب لو لسه مش شغال، ويسجّل دخول الحساب المساعد + PyTgCalls."""
    _require_telethon_config()
    global _ASSISTANT_THREAD, _ASSISTANT_CLIENT, _ASSISTANT_CALLS, _ASSISTANT2_CLIENT, _ASSISTANT2_CALLS, _ASSISTANT2_USER_ID
    if _ASSISTANT_THREAD is None:
        _ASSISTANT_THREAD = threading.Thread(target=_assistant_loop_worker, daemon=True)
        _ASSISTANT_THREAD.start()
        time.sleep(0.3)
    ready = _ASSISTANT2_READY if slot == 'channel' else _ASSISTANT_READY
    if ready.is_set():
        return True
    d = load_admin_data()
    session_str = d.get('assistant2_session') if slot == 'channel' else d.get('assistant_session')
    if not session_str:
        return False

    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    async def _start():
        global _ASSISTANT_CLIENT, _ASSISTANT_CALLS, _ASSISTANT_USER_ID, _ASSISTANT2_CLIENT, _ASSISTANT2_CALLS, _ASSISTANT2_USER_ID
        from telethon.sync import TelegramClient
        from telethon.sessions import StringSession
        from pytgcalls import PyTgCalls
        client = TelegramClient(StringSession(session_str), TELETHON_API_ID, TELETHON_API_HASH)
        await client.connect()
        try:
            me = await client.get_me()
            if slot == 'channel':
                _ASSISTANT2_USER_ID = me.id
            else:
                _ASSISTANT_USER_ID = me.id
        except Exception as ge:
            log_err('assistant_get_me_' + slot, ge)
        calls = PyTgCalls(client)
        try:
            from pytgcalls.types.stream import StreamEnded

            @calls.on_update()
            async def _assistant_on_update(_client, update):
                if isinstance(update, StreamEnded):
                    await _on_assistant_stream_end(update.chat_id, slot)
        except Exception as _reg_e:
            log_err('assistant_register_stream_end_' + slot, _reg_e)
        await calls.start()
        if slot == 'channel':
            _ASSISTANT2_CLIENT, _ASSISTANT2_CALLS = client, calls
            _ASSISTANT2_READY.set()
        else:
            _ASSISTANT_CLIENT, _ASSISTANT_CALLS = client, calls
            _ASSISTANT_READY.set()
    fut = asyncio.run_coroutine_threadsafe(_start(), _ASSISTANT_LOOP)
    try:
        fut.result(timeout=30)
        return True
    except Exception as e:
        log_err('ensure_assistant_runtime', e)
        return False

def _run_on_assistant(coro, timeout=60, slot='group'):
    fut = asyncio.run_coroutine_threadsafe(coro, _ASSISTANT_LOOP)
    return fut.result(timeout=timeout)
_BAN_ERROR_HINTS = ('banned', 'restricted', 'kicked', 'not a participant', 'chat_admin_required', 'channel_private', 'user_banned', 'usernotparticipant', 'forbidden')

def _looks_like_ban_error(e: Exception) -> bool:
    msg = str(e).lower()
    return any((h in msg for h in _BAN_ERROR_HINTS))

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _try_auto_unban_assistant(chat_id) -> bool:
    """محاولة فك حظر/تقييد حساب المساعد تلقائيًا داخل الجروب عن طريق صلاحيات البوت الرئيسي."""
    global _ASSISTANT_USER_ID
    if not _ASSISTANT_USER_ID:
        try:
            _ASSISTANT_USER_ID = _run_on_assistant(_ASSISTANT_CLIENT.get_me()).id
        except Exception:
            return False
    try:
        bot.unban_chat_member(chat_id, _ASSISTANT_USER_ID, only_if_banned=True)
        return True
    except Exception as ue:
        log_err('_try_auto_unban_assistant', ue)
        return False

def _ensure_assistant_in_group(chat_id, slot='group'):
    """لو الحساب المساعد لسه مش عضو في الجروب، يحاول يخش تلقائيًا برابط
    دعوة يستخرجه البوت الرئيسي، وبعدين البوت يرقّيه أدمن (بصلاحيات إدارة
    الاتصالات فقط) لو البوت نفسه عنده صلاحية الترقية أصلًا — أي فشل هنا
    بيتسجل في اللوج بس ومايوقفش محاولة التشغيل."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    client = _ASSISTANT2_CLIENT if slot == 'channel' else _ASSISTANT_CLIENT
    user_id = _ASSISTANT2_USER_ID if slot == 'channel' else _ASSISTANT_USER_ID
    try:
        if not user_id:
            user_id = _run_on_assistant(client.get_me(), slot=slot).id
    except Exception as e:
        log_err('_ensure_assistant_in_group_get_me', e)
        return
    already_in = False
    try:
        already_in = bot.get_chat_member(chat_id, user_id).status not in ('left', 'kicked')
    except Exception:
        already_in = False
    if not already_in:
        try:
            link = bot.export_chat_invite_link(chat_id)
        except Exception as e:
            log_err('_ensure_assistant_in_group_export_link', e)
            link = None
        if link:

            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            async def _join():
                from telethon.tl.functions.messages import ImportChatInviteRequest
                invite_hash = link.rstrip('/').split('/')[-1].lstrip('+')
                await client(ImportChatInviteRequest(invite_hash))
            try:
                _run_on_assistant(_join())
            except Exception as e:
                log_err('_ensure_assistant_in_group_join', e)
    try:
        bot.promote_chat_member(chat_id, user_id, can_manage_video_chats=True, can_invite_users=True)
    except Exception as e:
        log_err('_ensure_assistant_in_group_promote', e)

def _build_call_video_background(audio_path, thumbnail_url):
    """يبني فيديو خلفية من صورة غلاف الأغنية (thumbnail) + ملف الصوت، عشان
    لما حد يفتح اتصال الفيديو العادي أثناء تشغيل أغنية (صوت بس) يلاقي خلفية
    بدل الشاشة السودا. يرجّع مسار ملف mp4 جديد، أو None لو فشل لأي سبب —
    وفي الحالة دي بيفضل التشغيل صوت بس زي الأول من غير ما يوقف حاجة."""
    if not thumbnail_url or not shutil.which('ffmpeg'):
        return None
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        resp = requests.get(thumbnail_url, timeout=10)
        resp.raise_for_status()
        img_bytes = resp.content
    except Exception as e:
        log_err('_build_call_video_background_thumb', e)
        return None
    try:
        os.makedirs('downloads', exist_ok=True)
        base = hashlib.md5((str(audio_path) + str(time.time())).encode()).hexdigest()[:12]
        img_path = os.path.join('downloads', f'bg_{base}.jpg')
        out_path = os.path.join('downloads', f'bg_{base}.mp4')
        with open(img_path, 'wb') as f:
            f.write(img_bytes)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', img_path, '-i', audio_path, '-vf', 'scale=640:640:force_original_aspect_ratio=decrease,pad=640:640:(ow-iw)/2:(oh-ih)/2,format=yuv420p', '-c:v', 'libx264', '-tune', 'stillimage', '-c:a', 'aac', '-b:a', '192k', '-shortest', out_path], check=True, timeout=180)
        try:
            os.remove(img_path)
        except Exception:
            pass
        if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            return out_path
    except Exception as e:
        log_err('_build_call_video_background_ffmpeg', e)
    return None

def _cleanup_playback_files(info):
    """يحذف ملفات التشغيل المؤقتة التابعة لمجلد downloads فقط."""
    if not isinstance(info, dict):
        return
    downloads_dir = os.path.realpath(os.path.join(BASE_DIR, 'downloads'))
    for raw_path in info.get('cleanup_files', []):
        try:
            if not raw_path:
                continue
            target = os.path.realpath(os.fspath(raw_path))
            if os.path.commonpath((downloads_dir, target)) != downloads_dir:
                continue
            if os.path.isfile(target):
                os.remove(target)
                logger.info('PLAYBACK_CLEANUP | removed %s', os.path.basename(target))
        except Exception as e:
            log_err('cleanup_playback_file', e)

def assistant_play(chat_id, file_path, title='أغنية', thumbnail_url=None, cleanup_source=True):
    """يدخل الاتصال فعليًا ويشغّل الملف الصوتي عن طريق الحساب المساعد.
    لو اتبعتت thumbnail_url (غلاف الأغنية)، بيحاول يحط خلفية فيديو للأغنية
    في الاتصال العادي بدل ما يبقى صوت بس من غير أي صورة، ولو فشلت المحاولة
    لأي سبب بيكمل تشغيل الصوت عادي زي ما كان.
    لو الحساب المساعد محظور/مقيّد في الجروب، بيحاول يفك حظر نفسه تلقائيًا
    عن طريق صلاحيات البوت الرئيسي ثم يعيد المحاولة مرة واحدة."""
    slot = 'channel' if _is_channel_chat(chat_id) else 'group'
    if not ensure_assistant_runtime(slot):
        raise RuntimeError('حساب المساعد غير مسجل لهذا النوع من المحادثات')
    try:
        _ensure_assistant_in_group(chat_id, slot)
    except Exception as e:
        log_err('assistant_play_ensure_in_group', e)
    stream_path = file_path
    if thumbnail_url:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        bg_path = _build_call_video_background(file_path, thumbnail_url)
        if bg_path:
            stream_path = bg_path
    from pytgcalls.types import MediaStream

    calls = _ASSISTANT2_CALLS if slot == 'channel' else _ASSISTANT_CALLS
    async def _play():
        await calls.play(chat_id, MediaStream(stream_path))
    play_lock = _PLAY_LOCKS.setdefault(chat_id, threading.Lock())
    with play_lock:
        last_error = None
        for attempt in range(3):
            try:
                _run_on_assistant(_play())
                last_error = None
                break
            except Exception as e:
                last_error = e
                if _looks_like_ban_error(e):
                    log_err('assistant_play_banned_retry', e)
                    if slot == 'group' and _try_auto_unban_assistant(chat_id):
                        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                        time.sleep(1.2)
                        try:
                            _run_on_assistant(_play())
                            last_error = None
                            break
                        except Exception as e2:
                            raise AssistantBannedError('الحساب المساعد محظور/مقيّد في هذه المجموعة، وتعذّر فك الحظر تلقائيًا (تأكد إن البوت نفسه أدمن وله صلاحية فك الحظر).') from e2
                    raise AssistantBannedError('الحساب المساعد محظور/مقيّد في هذه المجموعة. تأكد إن البوت الرئيسي أدمن وله صلاحية (حظر أعضاء) عشان يقدر يفك حظره تلقائيًا، أو فك الحظر يدويًا ورقّي الحساب المساعد أدمن في الجروب.') from e
                if attempt < 2:
                    time.sleep(1.5 * (attempt + 1))
                    continue
                raise
    cleanup_files = []
    if cleanup_source:
        cleanup_files.append(file_path)
    if stream_path != file_path:
        cleanup_files.append(stream_path)
    _NOW_PLAYING[chat_id] = {
        'title': title,
        'file': stream_path,
        'cleanup_files': cleanup_files,
        'paused': False,
        'assistant_slot': slot,
        'generation': random.randint(1, 2000000000)
    }

async def _on_assistant_stream_end(chat_id, slot='group'):
    """لما الأغنية تخلص لوحدها (وصلت آخرها من غير أمر إيقاف يدوي):
    نمسح مينيو 'جاري التشغيل' ونخرج الحساب المساعد من الاتصال تلقائيًا."""
    info = _NOW_PLAYING.pop(chat_id, None)
    panel_id = info.get('panel_msg_id') if info else None
    if panel_id:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            bot.delete_message(chat_id, panel_id)
        except Exception as e:
            log_err('_on_assistant_stream_end_delete_panel', e)
    photo_id = info.get('panel_photo_id') if info else None
    if photo_id:
        try:
            bot.delete_message(chat_id, photo_id)
        except Exception as e:
            log_err('_on_assistant_stream_end_delete_photo', e)
    leave_succeeded = False
    try:
        calls = _ASSISTANT2_CALLS if slot == 'channel' else _ASSISTANT_CALLS
        await calls.leave_call(chat_id)
        leave_succeeded = True
    except Exception as e:
        log_err('_on_assistant_stream_end_leave', e)
    if leave_succeeded:
        _cleanup_playback_files(info)

def _auto_next_worker(chat_id, original_msg, title, duration, generation):
    """كانت هنا بتعيد استدعاء _do_play_song بنفس رسالة/كويري الأغنية اللي خلصت،
    يعني عمليًا بتعيد البحث عن نفس الاسم وتحمّل وتبعت نفس الأغنية تاني — وده
    اللي كان بيسبب "الأغنية بتتكرر" لأن كل مرة كانت بتفتح ثريد جديد يعيد نفسه
    لا نهائيًا. متعطّلة دلوقتي: الأغنية تتشغل مرة واحدة وتقف، والمستخدم لو عايز
    أغنية تانية يبعت أمر "شغل"/"يوت" جديد بنفسه."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return

def assistant_replay(chat_id):
    """يعيد تشغيل نفس الأغنية الحالية من البداية."""
    info = _NOW_PLAYING.get(chat_id)
    if not info:
        return
    from pytgcalls.types import MediaStream

    calls = _ASSISTANT2_CALLS if info.get('assistant_slot') == 'channel' else _ASSISTANT_CALLS
    async def _replay():
        await calls.play(chat_id, MediaStream(info['file']))
    _run_on_assistant(_replay())
    info['paused'] = False

def assistant_pause(chat_id):
    info = _NOW_PLAYING.get(chat_id) or {}
    calls = _ASSISTANT2_CALLS if info.get('assistant_slot') == 'channel' else _ASSISTANT_CALLS
    async def _p():
        await calls.pause(chat_id)
    _run_on_assistant(_p())
    if chat_id in _NOW_PLAYING:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        _NOW_PLAYING[chat_id]['paused'] = True

def assistant_resume(chat_id):
    info = _NOW_PLAYING.get(chat_id) or {}
    calls = _ASSISTANT2_CALLS if info.get('assistant_slot') == 'channel' else _ASSISTANT_CALLS
    async def _r():
        await calls.resume(chat_id)
    _run_on_assistant(_r())
    if chat_id in _NOW_PLAYING:
        _NOW_PLAYING[chat_id]['paused'] = False

def assistant_stop(chat_id):
    info_before_stop = _NOW_PLAYING.get(chat_id) or {}
    calls = _ASSISTANT2_CALLS if info_before_stop.get('assistant_slot') == 'channel' else _ASSISTANT_CALLS
    async def _s():
        await calls.leave_call(chat_id)
    _run_on_assistant(_s())
    info = _NOW_PLAYING.pop(chat_id, None)
    _cleanup_playback_files(info)
    panel_id = info.get('panel_msg_id') if info else None
    if panel_id:
        try:
            bot.delete_message(chat_id, panel_id)
        except Exception as e:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            log_err('assistant_stop_delete_panel', e)
    photo_id = info.get('panel_photo_id') if info else None
    if photo_id:
        try:
            bot.delete_message(chat_id, photo_id)
        except Exception as e:
            log_err('assistant_stop_delete_photo', e)

def assistant_seek(chat_id, seconds_delta):
    """تقديم/ترجيع — يعتمد على دعم النسخة المثبتة لـ seek، وإلا يعاد التشغيل من البداية."""
    info = _NOW_PLAYING.get(chat_id)
    if not info:
        return

    calls = _ASSISTANT2_CALLS if info.get('assistant_slot') == 'channel' else _ASSISTANT_CALLS
    async def _seek():
        try:
            await calls.seek(chat_id, seconds_delta)
        except Exception:
            from pytgcalls.types import MediaStream
            await calls.play(chat_id, MediaStream(info['file']))
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    _run_on_assistant(_seek())

def _run_async(coro):
    loop = asyncio.new_event_loop()
    try:
        return loop.run_until_complete(coro)
    finally:
        loop.close()
_LOGIN_LOOP = None
_LOGIN_THREAD = None

def _login_loop_worker():
    global _LOGIN_LOOP
    _LOGIN_LOOP = asyncio.new_event_loop()
    asyncio.set_event_loop(_LOGIN_LOOP)
    _LOGIN_LOOP.run_forever()

def _ensure_login_loop():
    global _LOGIN_THREAD
    if _LOGIN_THREAD is None or not _LOGIN_THREAD.is_alive():
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        _LOGIN_THREAD = threading.Thread(target=_login_loop_worker, daemon=True)
        _LOGIN_THREAD.start()
        while _LOGIN_LOOP is None:
            time.sleep(0.05)

def _run_on_login_loop(coro, timeout=30):
    _ensure_login_loop()
    fut = asyncio.run_coroutine_threadsafe(coro, _LOGIN_LOOP)
    return fut.result(timeout=timeout)

def assistant_validate_session(session_str, timeout=35):
    _require_telethon_config()
    from telethon import TelegramClient
    from telethon.sessions import StringSession
    async def _do():
        client = TelegramClient(StringSession(session_str), TELETHON_API_ID, TELETHON_API_HASH)
        await client.connect()
        try:
            me = await client.get_me()
            if not me:
                raise ValueError('الجلسة لم تُعرّف حساب تيليجرام')
            return client.session.save(), (getattr(me, 'phone', '') or '')
        finally:
            await client.disconnect()
    return _run_on_login_loop(_do(), timeout=timeout)

def _assistant_qr_login_worker(uid, chat_id, slot='group'):
    client = None
    try:
        _require_telethon_config()
        async def _create():
            from telethon import TelegramClient
            from telethon.sessions import StringSession
            c = TelegramClient(StringSession(), TELETHON_API_ID, TELETHON_API_HASH)
            await c.connect()
            return c, await c.qr_login()
        client, qr = _run_on_login_loop(_create(), timeout=30)
        try:
            import qrcode
        except ImportError:
            _ensure_pkg('qrcode[pil]', 'qrcode')
            import qrcode
        img = qrcode.make(qr.url)
        bio = io.BytesIO()
        bio.name = 'telegram_qr.png'
        img.save(bio, format='PNG')
        bio.seek(0)
        send_rich_media_photo(chat_id, bio, caption=f'{ce('history')} *امسح الباركود من تيليجرام: الإعدادات ← الأجهزة ← ربط جهاز مكتبي.*', parse_mode='MarkdownV2')
        async def _wait():
            from telethon.errors import SessionPasswordNeededError
            try:
                await qr.wait(timeout=180)
                return client.session.save()
            except SessionPasswordNeededError:
                return None
        session_str = _run_on_login_loop(_wait(), timeout=190)
        if not session_str:
            ADMIN_STATE[uid] = {'action': 'assistant2_2fa' if slot == 'channel' else 'assistant_2fa', 'client': client, 'phone': '', 'slot': slot}
            send_rich_text(chat_id, f'{ce('lock2')} *الحساب عليه تحقق بخطوتين. ابعت كلمة مرور الحساب هنا لإكمال تسجيل الدخول.*', parse_mode='MarkdownV2')
            return
        d = load_admin_data()
        phone = ''
        if slot == 'channel':
            d['assistant2_session'] = session_str
            d['assistant2_phone'] = phone
        else:
            d['assistant_session'] = session_str
            d['assistant_phone'] = phone
        save_admin_data(d)
        if slot == 'group':
            save_session_file(session_str, phone)
            reset_assistant_runtime()
        else:
            reset_assistant_runtime('channel')
        send_rich_text(chat_id, f'{ce('check')} *تم تسجيل المساعد {'الثاني للقنوات' if slot == 'channel' else 'الأول للكروبات'} بالباركود بنجاح.*', parse_mode='MarkdownV2')
        ADMIN_STATE.pop(uid, None)
    except Exception as e:
        log_err('assistant_qr_login_' + slot, e)
        try:
            send_rich_text(chat_id, f'{ce('ban_on')} *فشل تسجيل QR:* `{esc(str(e))}`', parse_mode='MarkdownV2')
        except Exception:
            pass
        ADMIN_STATE.pop(uid, None)
        if client is not None:
            try:
                _run_on_login_loop(client.disconnect(), timeout=10)
            except Exception:
                pass

def assistant_send_code(phone, timeout=25):
    _require_telethon_config()
    from telethon import TelegramClient
    from telethon.sessions import StringSession

    async def _do():
        client = TelegramClient(StringSession(), TELETHON_API_ID, TELETHON_API_HASH)
        await client.connect()
        sent = await client.send_code_request(phone)
        return (client, sent.phone_code_hash)
    return _run_on_login_loop(_do(), timeout=timeout)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def assistant_sign_in(client, phone, code_hash, code, timeout=30):
    from telethon.errors import SessionPasswordNeededError

    async def _do():
        try:
            await client.sign_in(phone=phone, code=code, phone_code_hash=code_hash)
        except SessionPasswordNeededError:
            raise NeedsTwoFA()
        session_str = client.session.save()
        await client.disconnect()
        return session_str
    return _run_on_login_loop(_do(), timeout=timeout)

def assistant_sign_in_2fa(client, password, timeout=30):

    async def _do():
        await client.sign_in(password=password)
        session_str = client.session.save()
        await client.disconnect()
        return session_str
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return _run_on_login_loop(_do(), timeout=timeout)

def play_control_markup(chat_id):
    """
    لوحة تحكم الأغنية بستايل رسالة الويلكم الخاص بالظبط — صف بحد أقصى
    زرارين (زي مافي send_welcome) عشان نص الزرار (زي 'إيقاف مؤقت') يظهر
    كامل من غير ما يتقطع، بإيموجي مميزة واحدة لكل زرار حسب وظيفته.
    كل الأزرار بلون أزرق (primary) موحّد.
    نفس الأفعال والـ callback_data بتاعة _plain_play_markup بالظبط.
    """
    mk = types.InlineKeyboardMarkup(row_width=2)
    mk.row(gbtn('استئناف', 'play_btn', callback_data=f'play_resume_{chat_id}'), pbtn('إيقاف مؤقت', 'mute_on', callback_data=f'play_pause_{chat_id}'))
    mk.row(pbtn('إعادة', 'loading', callback_data=f'play_replay_{chat_id}'))
    mk.row(pbtn('رجوع 15 ث', 'pack_left', callback_data=f'play_back_{chat_id}'), pbtn('تقديم 15 ث', 'arrow_r', callback_data=f'play_fwd_{chat_id}'))
    mk.row(dbtn('إيقاف التشغيل', 'ban_on', callback_data=f'play_stop_{chat_id}', style='danger'))
    return mk

def generate_now_playing_image(title: str, duration_str: str, requester: str, thumbnail_url: str | None=None, avatar_bytes: bytes | None=None) -> bytes | None:
    """
    يولّد صورة كارت Now Playing — تصميم زي مشغل الموسيقى:
    - خلفية ضبابية من صورة غلاف الأغنية نفسها (thumbnail الحقيقي من يوتيوب)
    - صورة غلاف مربعة على اليسار (بإطار أبيض) — نفس صورة الأغنية
    - شريط إياتصالايزر (موجات صوت) تحت العنوان
    - عنوان + بيانات على اليمين + شريط تقدم + أفاتار صاحب الطلب (لو متاح)
    - fallback على صورة المطور فقط لو تعذر تحميل صورة الأغنية
    - من غير أي شعارات/علامات تجارية لجهات تانية (زي شعارات منصات استماع) —
      التصميم عام وخاص بالبوت بس.
    """
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        import PIL
    except ImportError:
        return None
    try:
        import io
        import urllib.request
        from PIL import Image, ImageDraw, ImageFont, ImageFilter
        W, H = (1280, 480)
        ACCENT = (72, 118, 255)
        WHITE = (255, 255, 255)
        GRAY = (175, 180, 200)
        DARK = (10, 12, 22)

        def _f(sz):
            for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf', '/usr/share/fonts/TTF/DejaVuSans-Bold.ttf']:
                try:
                    return ImageFont.truetype(p, sz)
                except:
                    pass
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            return ImageFont.load_default()

        def _fr(sz):
            for p in ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf', '/usr/share/fonts/truetype/freefont/FreeSans.ttf']:
                try:
                    return ImageFont.truetype(p, sz)
                except:
                    pass
            return _f(sz)
        fn_title = _f(36)
        fn_sub = _fr(25)
        fn_meta = _fr(22)
        fn_footer = _fr(19)

        def tw(text, font):
            try:
                b = font.getbbox(text)
                return b[2] - b[0]
            except:
                return len(text) * 13
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        cover_img = None
        for _src in (thumbnail_url, DEVELOPER_PHOTO_URL):
            if not _src:
                continue
            try:
                req = urllib.request.Request(_src, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=6) as r:
                    raw = r.read()
                cover_img = Image.open(io.BytesIO(raw)).convert('RGB')
                break
            except Exception as de:
                logger.warning(f'cover_photo ({_src}): {de}')
        if cover_img:
            bg = cover_img.resize((W, H), Image.LANCZOS)
            bg = bg.filter(ImageFilter.GaussianBlur(radius=30))
            dark_layer = Image.new('RGB', (W, H), DARK)
            bg = Image.blend(bg, dark_layer, alpha=0.58)
        else:
            bg = Image.new('RGB', (W, H), DARK)
            drw = ImageDraw.Draw(bg)
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            for row in range(H):
                t = row / H
                drw.line([(0, row), (W, row)], fill=(int(10 + 30 * t), int(12 + 20 * t), int(22 + 55 * t)))
        img = bg.copy()
        draw = ImageDraw.Draw(img)
        PAD = 40
        COVER_S = 360
        BORDER = 6
        cx = PAD
        cy = (H - COVER_S) // 2
        draw.rectangle([cx - BORDER, cy - BORDER, cx + COVER_S + BORDER, cy + COVER_S + BORDER], fill=WHITE)
        if cover_img:
            cov = cover_img.resize((COVER_S, COVER_S), Image.LANCZOS)
        else:
            cov = Image.new('RGB', (COVER_S, COVER_S), (30, 35, 60))
        img.paste(cov, (cx, cy))
        TX = cx + COVER_S + BORDER + 44
        TW = W - TX - PAD
        ty = cy + 4
        draw.text((TX, ty), 'NOW PLAYING', font=fn_meta, fill=ACCENT)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        ty += 34
        words = title.split()
        lines2, cur = ([], '')
        for w_ in words:
            test = (cur + ' ' + w_).strip()
            if tw(test, fn_title) <= TW:
                cur = test
            else:
                if cur:
                    lines2.append(cur)
                cur = w_
        if cur:
            lines2.append(cur)
        lines2 = lines2[:3]
        if len(lines2) == 3 and tw(lines2[2], fn_title) > TW:
            lines2[2] = lines2[2][:26] + '...'
        for ln in lines2:
            draw.text((TX, ty), ln, font=fn_title, fill=WHITE)
            ty += 44
        ty += 6
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        eq_h = 34
        eq_n = 46
        eq_gap = TW / eq_n
        seed_src = (title or '') + (requester or '')
        for i in range(eq_n):
            h = 6 + abs(hash((seed_src, i))) % (eq_h - 6)
            bx = TX + int(i * eq_gap)
            bw = max(2, int(eq_gap * 0.55))
            color = ACCENT if i % 4 == 0 else (120, 126, 160)
            draw.rounded_rectangle([bx, ty + (eq_h - h), bx + bw, ty + eq_h], radius=bw // 2, fill=color)
        ty += eq_h + 22
        draw.text((TX, ty), 'Duration:', font=fn_sub, fill=GRAY)
        dw = tw(duration_str, fn_sub)
        draw.text((TX + TW - dw, ty), duration_str, font=fn_sub, fill=WHITE)
        ty += 36
        avatar_img = None
        if avatar_bytes:
            try:
                avatar_img = Image.open(io.BytesIO(avatar_bytes)).convert('RGB')
            except Exception:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                avatar_img = None
        rw = tw(requester, fn_sub)
        label = 'Requested by:'
        draw.text((TX, ty), label, font=fn_sub, fill=GRAY)
        if avatar_img:
            av_s = 30
            av = avatar_img.resize((av_s, av_s), Image.LANCZOS)
            mask = Image.new('L', (av_s, av_s), 0)
            ImageDraw.Draw(mask).ellipse([0, 0, av_s, av_s], fill=255)
            ax = TX + TW - rw - av_s - 10
            ay = ty - 3
            img.paste(av, (ax, ay), mask)
            draw.text((TX + TW - rw, ty), requester, font=fn_sub, fill=ACCENT)
        else:
            draw.text((TX + TW - rw, ty), requester, font=fn_sub, fill=ACCENT)
        ty += 44
        bar_h = 5
        bar_fill = int(TW * 0.65)
        draw.rounded_rectangle([TX, ty, TX + TW, ty + bar_h], radius=3, fill=(55, 60, 88))
        draw.rounded_rectangle([TX, ty, TX + bar_fill, ty + bar_h], radius=3, fill=WHITE)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        dot_x = TX + bar_fill
        draw.ellipse([dot_x - 7, ty - 5, dot_x + 7, ty + bar_h + 5], fill=WHITE)
        ty += bar_h + 12
        draw.text((TX, ty), '00:00', font=fn_footer, fill=GRAY)
        dw2 = tw(duration_str, fn_footer)
        draw.text((TX + TW - dw2, ty), duration_str, font=fn_footer, fill=GRAY)
        ty += 28
        footer = (BOT_DISPLAY_NAME or 'Bot Music').upper()
        fw = tw(footer, fn_footer)
        draw.text((TX + (TW - fw) // 2, ty + 4), footer, font=fn_footer, fill=GRAY)
        buf = io.BytesIO()
        img.save(buf, format='JPEG', quality=95)
        buf.seek(0)
        return buf.getvalue()
    except Exception as ex:
        log_err('generate_now_playing_image', ex)
        return None

def generate_now_playing_animation(title: str, duration_str: str, requester: str, thumbnail_url=None, avatar_bytes=None):
    """GIF loop لكارت التشغيل مع وهج نابض حول غلاف الأغنية."""
    try:
        from PIL import Image, ImageDraw, ImageFilter
        import io, math
        base = generate_now_playing_image(title, duration_str, requester, thumbnail_url, avatar_bytes)
        if not base:
            return None
        original = Image.open(io.BytesIO(base)).convert('RGB')
        frames = []
        for frame_no in range(12):
            frame = original.copy().convert('RGBA')
            glow = Image.new('RGBA', frame.size, (0, 0, 0, 0))
            gd = ImageDraw.Draw(glow)
            pulse = 0.5 + 0.5 * math.sin(frame_no * math.pi / 6)
            alpha = int(75 + 150 * pulse)
            gd.rounded_rectangle((27, 52, 407, 427), radius=18, outline=(72, 150, 255, alpha), width=8)
            glow = glow.filter(ImageFilter.GaussianBlur(9))
            frame = Image.alpha_composite(frame, glow)
            ImageDraw.Draw(frame).rounded_rectangle((32, 57, 402, 422), radius=14, outline=(100, 175, 255, min(255, alpha + 30)), width=3)
            frames.append(frame.convert('P', palette=Image.Palette.ADAPTIVE))
        out = io.BytesIO()
        frames[0].save(out, format='GIF', save_all=True, append_images=frames[1:], duration=110, loop=0, optimize=True, disposal=2)
        return out.getvalue()
    except Exception as ex:
        log_err('generate_now_playing_animation', ex)
        return None

def _plain_play_markup(chat_id):
    """لوحة تحكم التشغيل — أزرار عادية 100% (من غير icon_custom_emoji_id ومن
    غير style ملوّن)، بإيموجي نص عادي بسيط جوه كل زرار بدل الإيموجي المميزة،
    عشان تشتغل وتظهر صح في كل مكان (جروبات/قنوات) من غير ما تفشل أو تختفي."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    mk = types.InlineKeyboardMarkup(row_width=3)
    mk.row(types.InlineKeyboardButton('⏸ إيقاف مؤقت', callback_data=f'play_pause_{chat_id}'), types.InlineKeyboardButton('🔊 استئناف', callback_data=f'play_resume_{chat_id}'), types.InlineKeyboardButton('🔁 إعادة', callback_data=f'play_replay_{chat_id}'))
    mk.row(types.InlineKeyboardButton('⏪ رجوع 15 ث', callback_data=f'play_back_{chat_id}'), types.InlineKeyboardButton('⏩ تقديم 15 ث', callback_data=f'play_fwd_{chat_id}'))
    mk.row(types.InlineKeyboardButton('⏹ إيقاف التشغيل', callback_data=f'play_stop_{chat_id}'))
    return mk

def play_control_rich_html(chat_id):
    """ألوان مختلفة لأزرار التحكم فقط."""
    rows = [
        '<tg-button-row>' + rich_button_html('استئناف', callback_data=f'play_resume_{chat_id}', style='success', emoji_html=rce('play_btn')) + rich_button_html('إيقاف مؤقت', callback_data=f'play_pause_{chat_id}', style='primary', emoji_html=rce('mute_on')) + '</tg-button-row>',
        f'<tg-button-row>{rich_button_html('إعادة', callback_data=f'play_replay_{chat_id}', style='primary', emoji_html=rce('loading'))}</tg-button-row>',
        '<tg-button-row>' + rich_button_html('رجوع 15 ث', callback_data=f'play_back_{chat_id}', style='primary', emoji_html=rce('pack_left')) + rich_button_html('تقديم 15 ث', callback_data=f'play_fwd_{chat_id}', style='primary', emoji_html=rce('arrow_r')) + '</tg-button-row>',
        f'<tg-button-row>{rich_button_html('إيقاف التشغيل', callback_data=f'play_stop_{chat_id}', style='danger', emoji_html=rce('ban_on'))}</tg-button-row>'
    ]
    return ''.join(rows)

def _send_now_playing_panel(chat_id, title, duration_seconds, requester_name, thumbnail_url=None, requester_id=None, media_kind=None):
    """يبعت مينيو 'جاري التشغيل' بعد ما الأغنية/الفيديو يبدأ فعليًا في الاتصال —
    كله في رسالة واحدة (صورة + بيانات + أزرار ملوّنة بستايل تجربه.py) عن طريق
    sendRichMessage مع media مرفقة (InputRichMessageMedia)، بالظبط زي ما موضّح
    في core.telegram.org/bots/api#inputrichmessagemedia. لو الطريقة دي فشلت
    (مثلاً السيرفر مش داعم إرفاق media جوه Rich Message) بيرجع تلقائيًا لصورة
    عادية + رسالة Rich Message منفصلة للأزرار، ولو دي كمان فشلت بيرجع لرسالة
    نصية عادية بأزرار InlineKeyboard (ملوّنة لو أمكن، وإلا عادية 100%) عشان
    الأزرار متختفيش خالص.
    thumbnail_url: صورة غلاف الفيديو/الفيلم الحقيقية (تتحط في الكارت).
    requester_id: آيدي صاحب الطلب — لو موجود بنعمل منشن حقيقي قابل للضغط
    في سطر 'Requested By' بدل مجرد اسم نصي.
    media_kind: لو اتبعتت (مثلاً 'movie')، بتتحط سطر 'Type' في الكارت
    بيوضّح إنه فيلم، وشكل الميديت بيتحسب بالدقايق بس (من غير ثواني)."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    total_seconds = int(duration_seconds or 0)
    mins, secs = divmod(total_seconds, 60)
    if media_kind == 'movie':
        total_minutes = max(1, round(total_seconds / 60)) if total_seconds else 0
        duration_str = f'{total_minutes} minutes' if total_minutes else '—'
    else:
        duration_str = f'{mins}:{secs:02d} minutes'
    requester_display = esc_html(requester_name or '—')
    requester_html = f'<a href="tg://user?id={requester_id}">{requester_display}</a>' if requester_id else requester_display
    type_line = f'Type: {rce('play_btn')} Movie\n' if media_kind == 'movie' else ''
    caption = f'<b>NOW PLAYING</b>\n\n{type_line}Title: {esc_html(title)}\nDuration: {duration_str}\nRequested By: {requester_html}'
    buttons_html = play_control_rich_html(chat_id)
    avatar_bytes = None
    if requester_id:
        try:
            photos = bot.get_user_profile_photos(requester_id, limit=1)
            if photos and photos.total_count > 0:
                file_id = photos.photos[0][-1].file_id
                file_info = bot.get_file(file_id)
                avatar_bytes = bot.download_file(file_info.file_path)
        except Exception as e:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            log_err('_send_now_playing_panel_avatar', e)
    img_bytes = None
    gif_bytes = None
    try:
        gif_bytes = generate_now_playing_animation(title, duration_str, requester_name, thumbnail_url, avatar_bytes=avatar_bytes)
    except Exception as e:
        log_err('_send_now_playing_panel_animation', e)
    try:
        img_bytes = generate_now_playing_image(title, duration_str, requester_name, thumbnail_url, avatar_bytes=avatar_bytes)
    except Exception as e:
        log_err('_send_now_playing_panel_image', e)
    panel_msg_id = None
    photo_msg_id = None
    if gif_bytes:
        try:
            gif_io = io.BytesIO(gif_bytes)
            gif_io.name = 'now_playing.gif'
            sent = send_rich_media_animation(chat_id, gif_io, caption=caption, reply_markup=play_control_markup(chat_id), parse_mode='HTML')
            panel_msg_id = getattr(sent, 'message_id', None)
        except Exception as e:
            log_err('_send_now_playing_panel_animation_send', e)
    if not panel_msg_id and img_bytes:
        try:
            combined_html = '<img src="tg://photo?id=cover"/>\n\n' + caption + buttons_html
            panel_msg_id = send_rich_message_with_photo(chat_id, combined_html, img_bytes, media_id='cover')
        except Exception as e:
            log_err('_send_now_playing_panel_rich_photo', e)
    if not panel_msg_id:
        if img_bytes:
            try:
                photo_sent = send_rich_media_photo(chat_id, img_bytes)
                photo_msg_id = photo_sent.message_id
            except Exception as e:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                log_err('_send_now_playing_panel_photo', e)
        try:
            panel_msg_id = send_rich_message(chat_id, caption + buttons_html)
        except Exception as e:
            log_err('_send_now_playing_panel_rich', e)
    if not panel_msg_id:
        mk_colored = play_control_markup(chat_id)
        mk_plain = _plain_play_markup(chat_id)
        if img_bytes:
            try:
                sent = send_rich_media_photo(chat_id, img_bytes, caption=caption, reply_markup=mk_colored, parse_mode='HTML')
                panel_msg_id = sent.message_id
            except Exception as e:
                log_err('_send_now_playing_panel_photo_keyboard_colored', e)
                try:
                    sent = send_rich_media_photo(chat_id, img_bytes, caption=caption, reply_markup=mk_plain, parse_mode='HTML')
                    panel_msg_id = sent.message_id
                except Exception as e2:
                    log_err('_send_now_playing_panel_photo_keyboard_plain', e2)
        if not panel_msg_id:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            try:
                sent = send_rich_text(chat_id, caption, reply_markup=mk_colored, parse_mode='HTML')
                panel_msg_id = sent.message_id
            except Exception as e:
                log_err('_send_now_playing_panel_text_keyboard_colored', e)
                try:
                    sent = send_rich_text(chat_id, caption, reply_markup=mk_plain, parse_mode='HTML')
                    panel_msg_id = sent.message_id
                except Exception as e2:
                    log_err('_send_now_playing_panel_text_keyboard_plain', e2)
                    try:
                        sent = send_rich_text(chat_id, caption)
                        panel_msg_id = sent.message_id
                    except Exception as e3:
                        log_err('_send_now_playing_panel_plain', e3)
    _NOW_PLAYING.setdefault(chat_id, {}).update({'panel_msg_id': panel_msg_id, 'panel_photo_id': photo_msg_id})

@bot.message_handler(commands=['تشغيل_فيديو', 'فيديو'])
@bot.message_handler(func=lambda m: m.text and (m.text.strip().startswith(('تشغيل فيديو ', 'فيديو ', 'شغل فيلم ')) or m.text.strip() == 'شغل فيلم'))
def cmd_play_video(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    log_cmd(msg, '[تشغيل-فيديو]')
    threading.Thread(target=_do_play_video, args=(msg,), daemon=True).start()
_BOT_INTRO_CLIP_CACHE = {}

def _build_bot_intro_clip(duration=4):
    """يبني كليب انترو قصير (بضع ثواني) باسم البوت \\(وصورته لو موجودة\\)،
    بيتشغل في الاتصال قبل أي فيلم مباشرة كتوقيع/حقوق خاصة بالبوت — بالظبط
    زي شارة البداية في القنوات. الكليب بيتبني مرة واحدة بس ويتخزن على
    الديسك (باسم البوت الحالي كمفتاح كاش)، وبعدين بيتعاد استخدامه في كل
    مرة من غير ما يتبني تاني، عشان السرعة. يرجّع مسار الملف لو نجح، أو
    None لو فشل لأي سبب (وفي الحالة دي الفيلم بيتشغل عادي من غير انترو
    من غير ما يوقف حاجة)."""
    disp_name = BOT_DISPLAY_NAME or 'Bot Music'
    cache_key = f'{disp_name}|{WELCOME_IMAGE_URL}'
    cached = _BOT_INTRO_CLIP_CACHE.get(cache_key)
    if cached and os.path.exists(cached) and (os.path.getsize(cached) > 0):
        return cached
    if not shutil.which('ffmpeg'):
        return None

    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    def _load_image_bytes(src):
        if not src or not isinstance(src, str):
            return None
        try:
            if not src.startswith(('http://', 'https://')) and os.path.exists(src):
                with open(src, 'rb') as f:
                    return f.read()
            if src.startswith(('http://', 'https://')):
                import urllib.request
                req = urllib.request.Request(src, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=8) as r:
                    return r.read()
        except Exception:
            pass
        return None
    img_path = os.path.join('downloads', 'bot_intro_src.jpg')
    out_path = os.path.join('downloads', 'bot_intro_' + hashlib.md5(cache_key.encode()).hexdigest()[:10] + '.mp4')
    try:
        import io
        from PIL import Image, ImageDraw, ImageFont
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        os.makedirs('downloads', exist_ok=True)
        W, H = (1280, 720)
        ACCENT = (72, 118, 255)
        img = Image.new('RGB', (W, H), (10, 12, 22))
        draw = ImageDraw.Draw(img)
        for row in range(H):
            t = row / H
            draw.line([(0, row), (W, row)], fill=(int(10 + 30 * t), int(12 + 20 * t), int(22 + 55 * t)))
        logo_bytes = _load_image_bytes(WELCOME_IMAGE_URL) or _load_image_bytes(DEVELOPER_PHOTO_URL)
        logo_bottom = H // 2 - 20
        if logo_bytes:
            try:
                logo = Image.open(io.BytesIO(logo_bytes)).convert('RGB')
                logo.thumbnail((260, 260))
                lx = (W - logo.width) // 2
                ly = logo_bottom - logo.height
                draw.rectangle([lx - 6, ly - 6, lx + logo.width + 6, ly + logo.height + 6], outline=(255, 255, 255), width=4)
                img.paste(logo, (lx, ly))
            except Exception as e:
                log_err('_build_bot_intro_clip_logo', e)

        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        def _f(sz, bold=True):
            paths = ['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf', '/usr/share/fonts/truetype/freefont/FreeSansBold.ttf'] if bold else ['/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf', '/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf']
            for p in paths:
                try:
                    return ImageFont.truetype(p, sz)
                except Exception:
                    pass
            return ImageFont.load_default()
        fn_title = _f(54)
        fn_sub = _f(26, bold=False)

        def _center_text(text, font, y, fill):
            try:
                bbox = draw.textbbox((0, 0), text, font=font)
                tw_ = bbox[2] - bbox[0]
            except Exception:
                tw_ = len(text) * (font.size // 2 if hasattr(font, 'size') else 14)
            draw.text(((W - tw_) // 2, y), text, font=font, fill=fill)
        _center_text(disp_name, fn_title, logo_bottom + 30, (255, 255, 255))
        _center_text('يقدّم لكم', fn_sub, logo_bottom - 60, (175, 180, 200)) if logo_bytes else _center_text('يقدّم لكم', fn_sub, H // 2 - 70, (175, 180, 200))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        img.save(img_path, quality=92)
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-loop', '1', '-i', img_path, '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100', '-t', str(duration), '-vf', f'scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2,format=yuv420p', '-c:v', 'libx264', '-tune', 'stillimage', '-c:a', 'aac', '-b:a', '128k', '-shortest', out_path], check=True, timeout=60)
    except Exception as e:
        log_err('_build_bot_intro_clip', e)
        return None
    finally:
        try:
            os.remove(img_path)
        except Exception:
            pass
    if os.path.exists(out_path) and os.path.getsize(out_path) > 0:
        _BOT_INTRO_CLIP_CACHE[cache_key] = out_path
        return out_path
    return None

def _play_movie_source(chat_id, user, video_url, title_hint, reply_to_message_id=None, thumbnail_url=None):
    kw = {'reply_to_message_id': reply_to_message_id} if reply_to_message_id else {}
    wait = send_rich_text(chat_id, f'{ce('loading')} *جاري تحميل\\.\\.\\.*\n{ce('loading')} *قد يستغرق هذا ٥ دقايق بسبب حجم الفيلم*', parse_mode='MarkdownV2', **kw)
    path = None
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        d = load_admin_data()
        if not d.get('assistant_session'):
            raise RuntimeError('الحساب المساعد غير مفعّل؛ اربطه من /admin أولًا')
        path, title, duration = _download_direct_video(video_url, title_hint)
        intro_path = None
        try:
            intro_path = _build_bot_intro_clip()
        except Exception as e:
            log_err('_play_movie_source_build_intro', e)
        if intro_path:
            try:
                assistant_play(chat_id, intro_path, title=f'{BOT_DISPLAY_NAME or 'البوت'} 🎬', cleanup_source=False)
                time.sleep(4)
            except Exception as e:
                log_err('_play_movie_source_play_intro', e)
        assistant_play(chat_id, path, title=title)
        _NOW_PLAYING.setdefault(chat_id, {}).update({'requested_by': user.id, 'query': title, 'media_type': 'video', 'duration': int(duration or 0)})
        try:
            bot.delete_message(chat_id, wait.message_id)
        except Exception:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            pass
        _send_now_playing_panel(chat_id, title, duration, user.first_name, thumbnail_url=thumbnail_url, requester_id=user.id, media_kind='movie')
    except Exception as e:
        log_err('archive_movie_play', e)
        try:
            edit_rich_text(f'🚫 تعذر تشغيل الفيلم: {esc(str(e)[:220])}', chat_id, wait.message_id, parse_mode='MarkdownV2')
        except Exception:
            pass

@bot.callback_query_handler(func=lambda c: c.data.startswith('moviepick|'))
def handle_movie_selection(call):
    log_cb(call, '[moviepick]')
    try:
        _, key = call.data.split('|', 1)
        movie = _MOVIE_CACHE.get(key)
        if not movie:
            raise ValueError
        if time.time() - movie.get('created_at', 0) > 900:
            _MOVIE_CACHE.pop(key, None)
            answer_callback_no_emoji(call.id, 'انتهت صلاحية النتيجة؛ ابحث عن الفيلم مجددًا.', show_alert=True)
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            return
        if call.from_user.id != movie.get('requester_id'):
            answer_callback_no_emoji(call.id, 'هذا الاختيار لصاحب البحث فقط.', show_alert=True)
            return
        if not is_chat_admin(call.message.chat.id, call.from_user.id):
            answer_callback_no_emoji(call.id, 'تشغيل الأفلام متاح لمشرفي المجموعة فقط.', show_alert=True)
            return
        title, url = (movie['title'], movie['url'])
        thumbnail_url = movie.get('thumbnail')
    except (ValueError, KeyError):
        answer_callback_no_emoji(call.id, 'اختيار غير صالح', show_alert=True)
        return
    answer_callback_no_emoji(call.id, '🎬 جاري تحميل الفيلم وتشغيله في الاتصال...')
    try:
        edit_rich_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    except Exception:
        pass
    threading.Thread(target=_play_movie_source, args=(call.message.chat.id, call.from_user, url, title), kwargs={'thumbnail_url': thumbnail_url}, daemon=True).start()

def _do_play_video(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if admin_block_check(msg):
        return
    if not is_allowed_chat(msg):
        reply_rich_text(msg, f'{ce('ban_on')} *الأمر يعمل داخل المجموعات والقنوات فقط\\!*', parse_mode='MarkdownV2')
        return
    if not is_chat_admin(msg.chat.id, msg.from_user.id):
        return
    raw_text = msg.text.strip()
    is_movie_cmd = raw_text.startswith('شغل فيلم')
    query = re.sub('^/?(?:تشغيل\\s+فيديو|فيديو|تشغيل_فيديو|شغل\\s+فيلم)(?:\\s+|$)', '', raw_text, count=1).strip()
    if not query:
        if is_movie_cmd:
            reply_rich_text(msg, f'\n{ce('play_btn')} *《 مشغّل الأفلام 》* {ce('bolt')}\n\n{ce('target')} *عايز تشغّل فيلم ايه دلوقتي؟*\n{ce('sparkles')} *اكتب اسم الفيلم بعد كلمة شغل فيلم:*\n`شغل فيلم اسم الفيلم`\n', parse_mode='MarkdownV2')
        else:
            reply_rich_text(msg, f'\n{ce('play_btn')} *《 مشغّل الفيديو 》* {ce('bolt')}\n\n{ce('target')} *عايز تشغّل فيديو ايه دلوقتي؟*\n{ce('sparkles')} *اكتب اسم الفيديو أو رابطه بعد كلمة تشغيل فيديو:*\n`تشغيل فيديو اسم أو رابط الفيديو`\n', parse_mode='MarkdownV2')
        return
    if contains_explicit_content(query):
        reply_explicit_blocked(msg)
        return
    if is_movie_cmd and (not _is_video_url(query)) and (not query.lower().startswith(('http://', 'https://'))):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        wait = reply_rich_text(msg, '🔎 جاري البحث عن أفلام متاحة قانونيًا...')
        try:
            movies = _archive_movie_search(query, limit=5)
            try:
                bot.delete_message(msg.chat.id, wait.message_id)
            except Exception:
                pass
            if not movies:
                reply_rich_text(msg, '❗ لم أجد فيلمًا بهذا الاسم في أرشيف الأفلام المجانية والملكية العامة.')
                return
            mk = types.InlineKeyboardMarkup(row_width=1)
            for movie in movies:
                short = movie['title'][:48] + '…' if len(movie['title']) > 48 else movie['title']
                key = hashlib.sha256(movie['url'].encode('utf-8')).hexdigest()[:16]
                _MOVIE_CACHE[key] = {**movie, 'requester_id': msg.from_user.id, 'created_at': time.time()}
                if len(_MOVIE_CACHE) > 200:
                    _MOVIE_CACHE.pop(next(iter(_MOVIE_CACHE)))
                mk.add(dbtn(f'{short}', 'play_btn', callback_data=f'moviepick|{key}', style='primary'))
            reply_rich_text(msg, '🎬 *اختر فيلمًا متاحًا للتشغيل في الاتصال:*\n📌 اضغط على أحد الأزرار لبدء التحميل والتشغيل.', reply_markup=mk, parse_mode='Markdown')
        except Exception as e:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            log_err('archive_movie_search', e)
            try:
                bot.delete_message(msg.chat.id, wait.message_id)
            except Exception:
                pass
            reply_rich_text(msg, '❗ تعذر البحث في أرشيف الأفلام حاليًا.')
        return
    if is_movie_cmd and query.lower().startswith(('http://', 'https://')) and (not _is_video_url(query)):
        threading.Thread(target=_play_movie_source, args=(msg.chat.id, msg.from_user, query, 'فيلم'), daemon=True).start()
        return
    wait = reply_rich_text(msg, f'{ce('loading')} *جاري تحميل الفيديو وتشغيله في الاتصال\\.\\.\\.*', parse_mode='MarkdownV2')
    try:
        d = load_admin_data()
        if not d.get('assistant_session'):
            raise RuntimeError('الحساب المساعد غير مفعّل؛ اربطه من /admin أولًا')
        os.makedirs('downloads', exist_ok=True)
        video_url = query
        if not _is_video_url(query):
            _, video_url = _youtube_search_first(query)
        vid = _extract_video_id(video_url)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        thumbnail_url = _youtube_thumbnail_url(vid)

        def _progress(source_name):
            try:
                edit_rich_text(f'{ce('loading')} *جاري تحميل الفيديو وتشغيله في الاتصال\\.\\.\\.*', msg.chat.id, wait.message_id, parse_mode='MarkdownV2')
            except Exception:
                pass
        path, video_title, video_duration = download_media(video_url, media_type='mp4', quality=1080, progress_cb=_progress, deadline=600)
        meta_cached = _YT_META_CACHE.get(vid, {}) if vid else {}
        if not video_title or str(video_title).strip() in ('ملف YouTube', 'ملف يوتيوب', ''):
            video_title = meta_cached.get('title') or video_title or query
        if not video_duration:
            video_duration = meta_cached.get('duration') or 0
        info = {'title': video_title, 'duration': video_duration}
        assistant_play(msg.chat.id, path, title=info.get('title') or query)
        _NOW_PLAYING.setdefault(msg.chat.id, {}).update({'requested_by': msg.from_user.id, 'query': query, 'media_type': 'video', 'duration': int(info.get('duration') or 0)})
        try:
            bot.delete_message(msg.chat.id, wait.message_id)
        except Exception:
            pass
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        _send_now_playing_panel(msg.chat.id, info.get('title') or query, info.get('duration'), msg.from_user.first_name, thumbnail_url=thumbnail_url, requester_id=msg.from_user.id)
    except Exception as e:
        log_err('cmd_play_video', e)
        try:
            edit_rich_text(f'{ce('ban_on')} *تعذر تشغيل الفيديو:* `{esc(str(e)[:180])}`', msg.chat.id, wait.message_id, parse_mode='MarkdownV2')
        except Exception:
            pass

@bot.message_handler(func=lambda m: bool(m.text) and re.fullmatch('/?(?:شغل|تشغيل)(?:@[A-Za-z0-9_]+)?', m.text.strip(), re.I))
def cmd_play_ask(msg):
    log_cmd(msg, '[شغل-ask]')
    reply_rich_text(msg, f'\n{ce('music2')} *《 مشغّل الأغاني 》* {ce('bolt')}\n\n{ce('target')} *عايز تشغّل ايه دلوقتي؟*\n{ce('sparkles')} *اكتب اسم الأغنية بعد كلمة شغل:*\n`شغل اسم الأغنية`\n', parse_mode='MarkdownV2')

@bot.message_handler(commands=['شغل', 'تشغيل'])
@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith(('شغل ', 'تشغيل ')))
@bot.channel_post_handler(func=lambda m: bool(m.text) and re.match('^/?(?:شغل|تشغيل)(?:@[A-Za-z0-9_]+)?(?:\\s+|$)', m.text.strip(), re.I))
def cmd_play_song(msg):
    log_cmd(msg, '[شغل-search]')
    threading.Thread(target=_do_play_song_search, args=(msg,), daemon=True).start()

def _do_play_song_search(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """أمر شغل/تشغيل: لو رابط مباشر يشغّله على طول، ولو اسم أغنية
    يبعت قائمة بأسماء نتائج البحث (زي أمر يوت بالظبط) عشان المستخدم يختار،
    بدل ما يختار البوت أول نتيجة لوحده."""
    if admin_block_check(msg):
        return
    if not is_allowed_chat(msg):
        reply_rich_text(msg, f'{ce('ban_on')} *الأمر ده يعمل داخل المجموعات والقنوات فقط\\!*', parse_mode='MarkdownV2')
        return
    if msg.chat.type == 'channel':
        requester = type('ChannelRequester', (), {'id': msg.chat.id, 'first_name': msg.chat.title or 'القناة', 'username': None})()
    else:
        requester = msg.from_user
        if not requester or not is_chat_admin(msg.chat.id, requester.id):
            return
    raw_text = msg.text.strip()
    query = re.sub('^/?(?:شغل|تشغيل)(?:@[A-Za-z0-9_]+)?(?:\\s+|$)', '', raw_text, count=1, flags=re.I).strip()
    if not query:
        reply_rich_text(msg, f'{ce('warn')} اكتب اسم الأغنية بعد كلمة `شغل`\\.', parse_mode='MarkdownV2')
        return
    if contains_explicit_content(query):
        reply_explicit_blocked(msg)
        return
    if _TIKTOK_URL_RE.search(query):
        threading.Thread(target=_play_tiktok_url, args=(msg.chat.id, query, requester, msg.message_id), daemon=True, name='tiktok-voice-play').start()
        return
    if _is_video_url(query):
        threading.Thread(target=_play_song_from_url, args=(msg.chat.id, query, requester, msg.message_id), daemon=True).start()
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    wait = reply_rich_text(msg, f'{ce('loading')} جاري البحث\\.\\.\\.', parse_mode='MarkdownV2')
    bot.send_chat_action(msg.chat.id, 'typing')
    try:
        results = _youtube_search_multi(query, limit=5)
    except Exception as e:
        try:
            bot.delete_message(msg.chat.id, wait.message_id)
        except Exception:
            pass
        reply_rich_text(msg, f'{ce('warn')} خطأ: `{esc(str(e))}`', parse_mode='MarkdownV2')
        return
    try:
        bot.delete_message(msg.chat.id, wait.message_id)
    except Exception:
        pass
    if not results:
        reply_rich_text(msg, f'{ce('warn')} لا توجد نتائج مناسبة للأغنية\\.', parse_mode='MarkdownV2')
        return
    mk = types.InlineKeyboardMarkup(row_width=1)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    owner_id = 0 if msg.chat.type == 'channel' else requester.id
    for idx, (title, vid) in enumerate(results, start=1):
        short = title[:38] + '…' if len(title) > 38 else title
        mk.add(dbtn(f'{idx} ‹ {short} ›', 'music2', callback_data=f'playsel|{vid}|{owner_id}'))
    reply_rich_text(msg, f'{SEP}\n{ce('music')} *اختر الأغنية للتشغيل في الاتصال:*\n{SEP}', reply_markup=mk, parse_mode='MarkdownV2')

@bot.callback_query_handler(func=lambda c: c.data.startswith('playsel|'))
def handle_play_selection(call):
    log_cb(call, '[playsel]')
    parts = call.data.split('|')
    vid = parts[1]
    owner_id = int(parts[2]) if len(parts) > 2 else None
    if owner_id == 0:
        if call.message.chat.type != 'channel' or not is_chat_admin(call.message.chat.id, call.from_user.id):
            answer_callback_no_emoji(call.id, '🚫 الاختيار لمشرفي القناة فقط.', show_alert=True)
            return
    elif owner_id is not None and call.from_user.id != owner_id:
        answer_callback_no_emoji(call.id, '🚫 الأمر ده لصاحب البحث بس، اكتب شغل وابحث بنفسك.', show_alert=True)
        return
    url = f'https://www.youtube.com/watch?v={vid}'
    answer_callback_no_emoji(call.id, '🎵 جاري التحميل...')
    try:
        edit_rich_reply_markup(call.message.chat.id, call.message.message_id, reply_markup=None)
    except Exception:
        pass
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    threading.Thread(target=_play_song_from_url, args=(call.message.chat.id, url, call.from_user, None), daemon=True).start()

def _play_song_from_url(chat_id, video_url, requested_by, reply_to_message_id=None):
    """تحميل الأغنية المُختارة (برابطها المحدد) وتشغيلها في الاتصال عبر الحساب المساعد
    مباشرة — من غير ما تتبعت كملف صوتي منفصل، وبعدين مينيو تحكم عادي (بدون
    إيموجي أو أزرار ملوّنة) عشان يشتغل في القنوات كمان من غير ما يفشل."""
    kw = {}
    if reply_to_message_id:
        kw['reply_to_message_id'] = reply_to_message_id
    wait = send_rich_text(chat_id, f'{ce('loading')} جاري تحميل الأغنية وتشغيلها في الاتصال\\.\\.\\.', parse_mode='MarkdownV2', **kw)
    _used_source = {'name': 'Prexzy API'}

    def _progress(source_name):
        _used_source['name'] = source_name
        try:
            edit_rich_text(f'{ce('loading')} جاري تحميل الأغنية\\.\\.\\.', chat_id, wait.message_id, parse_mode='MarkdownV2')
        except Exception:
            pass
    try:
        vid = _extract_video_id(video_url)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        d = load_admin_data()
        assistant_slot = 'channel' if _is_channel_chat(chat_id) else 'group'
        required_session = d.get('assistant2_session') if assistant_slot == 'channel' else d.get('assistant_session')
        if not required_session:
            try:
                edit_rich_text('الحساب المساعد الخاص بهذا النوع من المحادثات غير مفعّل! فعّله من /admin أولاً.', chat_id, wait.message_id)
            except Exception:
                pass
            return
        meta_cached = _YT_META_CACHE.get(vid, {}) if vid else {}
        file_path, title, duration = download_media(video_url, media_type='mp3', progress_cb=_progress, deadline=300, known_meta=(meta_cached.get('title'), meta_cached.get('duration')))
        if not title or title.strip() in ('ملف YouTube', 'ملف يوتيوب', ''):
            title = meta_cached.get('title') or title or 'ملف يوتيوب'
        if not duration:
            duration = meta_cached.get('duration') or 0
        thumbnail_url = _youtube_thumbnail_url(vid)
        try:
            assistant_play(chat_id, file_path, title=title)
        except AssistantBannedError as be:
            log_err('assistant_play_banned', be)
            try:
                edit_rich_text(f'الحساب المساعد محظور فى الجروب! {be}\nلو البوت أدمن، هيحاول يفك الحظر تلقائيًا في المرة الجاية.', chat_id, wait.message_id)
            except Exception:
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                pass
            return
        except Exception as e:
            log_err('assistant_play', e)
            try:
                edit_rich_text(f'تعذر دخول الاتصال: {str(e)[:300]}\nتأكد إن الاتصال شغّال وإن الحساب المساعد أدمن في الجروب.', chat_id, wait.message_id)
            except Exception:
                pass
            return
        _NOW_PLAYING.setdefault(chat_id, {}).update({'requested_by': requested_by.id, 'query': title, 'duration': int(duration or 0)})
        try:
            bot.delete_message(chat_id, wait.message_id)
        except Exception:
            pass
        _send_now_playing_panel(chat_id, title, duration, requested_by.first_name, thumbnail_url=thumbnail_url, requester_id=requested_by.id)
        _notify_admin_play(chat_id, title, 'اتصال', _used_source['name'])
    except Exception as e:
        log_err('_play_song_from_url', e)
        try:
            edit_rich_text('تعذر تحميل الأغنية دي! جرب تختار نتيجة تانية أو رابط YouTube مباشر.', chat_id, wait.message_id)
        except Exception:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            pass

@bot.callback_query_handler(func=lambda c: c.data.startswith('play_'))
def handle_play_controls(call):
    log_cb(call, '[play_ctrl]')
    chat_id = call.message.chat.id
    parts = call.data.split('_')
    action = parts[1]
    current = _NOW_PLAYING.get(chat_id)
    caller_id = call.from_user.id
    owner_id = (current or {}).get('requested_by')
    if not current:
        answer_callback_no_emoji(call.id, 'لا يوجد تشغيل حالي', show_alert=True)
        return
    if caller_id != owner_id and (not is_developer(caller_id)) and (not is_chat_admin(chat_id, caller_id)):
        answer_callback_no_emoji(call.id, 'بطل بَعبَصة يا خول — الزرار لصاحب التشغيل أو الأدمن بس', show_alert=True)
        return
    try:
        if action == 'resume':
            assistant_resume(chat_id)
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            answer_callback_no_emoji(call.id, '▶️ جاري التشغيل')
        elif action == 'pause':
            assistant_pause(chat_id)
            answer_callback_no_emoji(call.id, '⏸️ تم الإيقاف المؤقت')
        elif action == 'stop':
            assistant_stop(chat_id)
            answer_callback_no_emoji(call.id, '🚫 تم إيقاف التشغيل والخروج من الاتصال')
        elif action == 'skip':
            assistant_stop(chat_id)
            answer_callback_no_emoji(call.id, '⏭ تم تخطي الأغنية')
        elif action == 'back':
            assistant_seek(chat_id, -15)
            answer_callback_no_emoji(call.id, '⏪ تم الترجيع 15 ثانية')
        elif action == 'fwd':
            assistant_seek(chat_id, 15)
            answer_callback_no_emoji(call.id, '⏩ تم التقديم 15 ثانية')
        elif action == 'replay':
            assistant_replay(chat_id)
            answer_callback_no_emoji(call.id, '🔁 جاري إعادة تشغيل الأغنية من البداية')
        elif action == 'loop':
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            answer_callback_no_emoji(call.id, '🔁 التكرار قيد التطوير')
        elif action == 'info':
            info = _NOW_PLAYING.get(chat_id)
            if info:
                answer_callback_no_emoji(call.id, f'🎵 {info.get('title', '—')}\n{('⏸️ متوقف مؤقتاً' if info.get('paused') else '▶️ يعزف الآن')}', show_alert=True)
            else:
                answer_callback_no_emoji(call.id, 'لا يوجد تشغيل حالي', show_alert=True)
        else:
            answer_callback_no_emoji(call.id, '✅ تم')
    except Exception as e:
        log_err('handle_play_controls', e)
        answer_callback_no_emoji(call.id, '🚫 الحساب المساعد غير متصل بالاتصال حاليًا', show_alert=True)

def _notify_admin_error(where, e):
    """يبعت نص الإيرور كامل للأدمن (DEVELOPER_IDS) عشان تشوفه فورًا من غير ما تفتح لوج السيرفر."""
    log_err(where, e)
    tb = traceback.format_exc()
    text = f'🚨 خطأ في [{where}]:\n{e}\n\n{tb[-3500:]}'
    for uid in DEVELOPER_IDS:
        try:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            send_rich_text(uid, text)
        except Exception:
            pass

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('مميزات البوت', 'مميزات اخرى', 'المميزات', 'مميزات'))
def open_features_menu(msg):
    try:
        send_native_message(msg.chat.id, '*• أهلاً بك عزيزي في مميزات البوت*', parse_mode='MarkdownV2', reply_markup=build_features_menu())
    except Exception as e:
        _notify_admin_error('open_features_menu', e)

@bot.message_handler(func=lambda m: m.text and m.text.strip() in FEATURE_LABELS)
def on_feature_label_text(msg):
    key = FEATURE_LABELS[msg.text.strip()]
    _run_feature_job(msg.chat.id, key)

@bot.message_handler(func=lambda m: True, content_types=['photo', 'video', 'document', 'sticker', 'voice', 'audio', 'animation'])
def _track_groups_and_users(msg):
    try:

        def _upd(d):
            if msg.chat.type == 'private':
                if msg.from_user.id not in d['users']:
                    d['users'].append(msg.from_user.id)
            elif msg.chat.type in ('group', 'supergroup'):
                cid = str(msg.chat.id)
                link = f'https://t.me/{msg.chat.username}' if msg.chat.username else None
                info = d['groups'].get(cid)
                if not info or info.get('title') != msg.chat.title or info.get('link') != link:
                    d['groups'][cid] = {'title': msg.chat.title or 'بدون اسم', 'link': link}
        update_admin_data(_upd)
    except Exception as e:
        log_err('track_media', e)
RANK_TIERS = ['main_owners', 'owners', 'creators', 'admins', 'premium']
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
RANK_META = {'main_owners': {'level': 4, 'label': 'مالك أساسي', 'plural': 'المالكين الاساسين', 'emoji': '👑', 'emoji_key': 'trophy', 'keywords': ('مالك اساسي', 'مالك أساسي', 'المالك الاساسي', 'المالك الأساسي')}, 'owners': {'level': 3, 'label': 'مالك', 'plural': 'المالكين', 'emoji': '🏅', 'emoji_key': 'medal', 'keywords': ('مالك',)}, 'creators': {'level': 2, 'label': 'منشئ', 'plural': 'المنشئين', 'emoji': '✨', 'emoji_key': 'sparkles', 'keywords': ('منشئ', 'منشيء')}, 'admins': {'level': 1, 'label': 'أدمن', 'plural': 'الادمنيه', 'emoji': '⚙️', 'emoji_key': 'cogwheel', 'keywords': ('ادمن', 'أدمن', 'مدير')}, 'premium': {'level': 0, 'label': 'مميز', 'plural': 'المميزين', 'emoji': '💎', 'emoji_key': 'diamond', 'keywords': ('مميز',)}}

def _rank_get_level(user_id):
    if is_developer(user_id):
        return 5
    d = load_admin_data()
    for tier in RANK_TIERS:
        if user_id in d.get(tier, []):
            return RANK_META[tier]['level']
    return -1

def get_user_rank_key(user_id):
    """اسم أعلى رتبة عند المستخدم، أو None لو عضو عادي (مطوّر بيرجع 'developer')."""
    if is_developer(user_id):
        return 'developer'
    d = load_admin_data()
    for tier in RANK_TIERS:
        if user_id in d.get(tier, []):
            return tier
    return None

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def rank_display_name(rank_key):
    if rank_key == 'developer':
        return 'مطوّر البوت'
    if rank_key is None:
        return 'عضو عادي'
    return RANK_META.get(rank_key, {}).get('label', rank_key)

def can_manage_tier(actor_id, tier):
    """هل يقدر actor_id يضيف/يشيل حد في الرتبة دي؟ (لازم يكون أعلى منها بمستوى واحد على الأقل)"""
    return _rank_get_level(actor_id) > RANK_META[tier]['level']

def _resolve_tier_from_text(word):
    word = (word or '').strip()
    for tier, meta in RANK_META.items():
        if word in meta['keywords']:
            return tier
    return None

def _format_user_line(user_id):
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        chat = bot.get_chat(user_id)
        name = chat.first_name or chat.title or 'بدون اسم'
        uname = f'@{chat.username}' if chat.username else ''
        return f'{esc(name)} {esc(uname)} \\- `{user_id}`'
    except Exception:
        return f'`{user_id}`'

def _rank_list_text(tier):
    meta = RANK_META[tier]
    d = load_admin_data()
    ids = d.get(tier, [])
    header = f'{ce(meta['emoji'], meta['emoji_key'])} *{esc(meta['plural'])} \\({len(ids)}\\)*'
    if not ids:
        return f'{header}\n{ce('warn')} القائمة فاضية حاليًا\\.'
    lines = [header, SEP]
    for uid in ids:
        lines.append(f'{ce('eyes')} {_format_user_line(uid)}')
    return '\n'.join(lines)

def _make_rank_view_handler(tier):

    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    def handler(msg):
        reply_rich_text(msg, _rank_list_text(tier), parse_mode='MarkdownV2')
    return handler
bot.message_handler(func=lambda m: m.text and m.text.strip() in ('المالكين الاساسين', 'المالك الاساسي', 'المالك الأساسي'))(_make_rank_view_handler('main_owners'))
bot.message_handler(func=lambda m: m.text and m.text.strip() == 'المالكين')(_make_rank_view_handler('owners'))
bot.message_handler(func=lambda m: m.text and m.text.strip() == 'المنشئين')(_make_rank_view_handler('creators'))
bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الادمنيه', 'المدراء'))(_make_rank_view_handler('admins'))
bot.message_handler(func=lambda m: m.text and m.text.strip() == 'المميزين')(_make_rank_view_handler('premium'))

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'معلوماتي')
def cmd_my_info(msg):
    u = msg.from_user
    rank_name = rank_display_name(get_user_rank_key(u.id))
    lines = [f'{ce('graph')} *معلوماتي*', SEP, f'{ce('eyes')} *الاسم:* {esc(u.first_name or '')}', f'{ce('link2')} *اليوزر:* ' + (esc('@' + u.username) if u.username else 'لا يوجد'), f'{ce('info_box')} *الآيدي:* `{u.id}`', f'{ce('medal')} *رتبتك في البوت:* {esc(rank_name)}']
    if is_group(msg):
        in_grp = 'أدمن في المجموعة' if is_chat_admin(msg.chat.id, u.id) else 'عضو عادي في المجموعة'
        lines.append(f'{ce('pack_shield_1')} *في هذه المجموعة:* {esc(in_grp)}')
    reply_rich_text(msg, '\n'.join(lines), parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith(('تعيين الايدي ', 'حذف الايدي ')))
def cmd_set_id_rank(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    text = msg.text.strip()
    removing = text.startswith('حذف الايدي ')
    rest = text[len('حذف الايدي '):] if removing else text[len('تعيين الايدي '):]
    rest = rest.strip()
    m = re.match('^(.*?)(\\d{5,})\\s*$', rest)
    target_id = None
    tier_word = rest
    if m:
        tier_word, target_id = (m.group(1).strip(), int(m.group(2)))
    elif msg.reply_to_message:
        target_id = msg.reply_to_message.from_user.id
    if target_id is None:
        reply_rich_text(msg, f'{ce('warn')} *الصيغة:* `تعيين الايدي <الرتبة> <الآيدي>` \\(أو رد على المستخدم\\)\\.\n{ce('bulb')} الرتب المتاحة: مالك اساسي / مالك / منشئ / ادمن / مميز\\.', parse_mode='MarkdownV2')
        return
    tier = _resolve_tier_from_text(tier_word)
    if not tier:
        reply_rich_text(msg, f'{ce('warn')} *الرتبة مش معروفة\\.* استخدم: مالك اساسي / مالك / منشئ / ادمن / مميز\\.', parse_mode='MarkdownV2')
        return
    if not can_manage_tier(msg.from_user.id, tier):
        reply_rich_text(msg, f'{ce('ban_on')} *صلاحياتك مش كافية لإدارة رتبة* {esc(RANK_META[tier]['label'])}\\.', parse_mode='MarkdownV2')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return

    def _upd(d):
        lst = d.setdefault(tier, [])
        if removing:
            if target_id in lst:
                lst.remove(target_id)
        else:
            for other_tier in RANK_TIERS:
                if other_tier != tier and target_id in d.get(other_tier, []):
                    d[other_tier].remove(target_id)
            if target_id not in lst:
                lst.append(target_id)
    update_admin_data(_upd)
    meta = RANK_META[tier]
    if removing:
        reply_rich_text(msg, f'{ce('check')} تم حذف `{target_id}` من *{esc(meta['plural'])}*\\.', parse_mode='MarkdownV2')
    else:
        reply_rich_text(msg, f'{ce('check')} تم تعيين `{target_id}` كـ *{esc(meta['label'])}* \\({esc(meta['plural'])}\\)\\.', parse_mode='MarkdownV2')

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _has_channel_rank(user_id):
    return is_developer(user_id) or _rank_get_level(user_id) >= RANK_META['admins']['level']

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'اضف قناه')
def cmd_add_force_channel(msg):
    if not _has_channel_rank(msg.from_user.id):
        return
    ADMIN_STATE[msg.from_user.id] = {'action': 'fs_add_link', 'btn': {}}
    reply_rich_text(msg, f'{ce('globe2')} *ابعت يوزر القناة \\(@channel\\) أو آيدي القناة \\(بالأرقام\\)\\.*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'حذف قناه')
def cmd_remove_force_channel(msg):
    if not _has_channel_rank(msg.from_user.id):
        return
    ADMIN_STATE[msg.from_user.id] = {'action': 'fs_remove'}
    reply_rich_text(msg, f'{ce('trash')} *ابعت يوزر القناة أو آيدي القناة اللي عايز تشيلها\\.*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('اضف رابط', 'ضـع رابط', 'ضع رابط') or (m.text and m.text.strip().startswith(('اضف رابط ', 'ضـع رابط ', 'ضع رابط '))))
def cmd_set_official_link(msg):
    if is_group(msg):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        reply_rich_text(msg, f'{ce('ban_on')} الأمر ده بخاص البوت بس\\.', parse_mode='MarkdownV2')
        return
    if not _has_channel_rank(msg.from_user.id):
        return
    for prefix in ('اضف رابط ', 'ضـع رابط ', 'ضع رابط '):
        if msg.text.strip().startswith(prefix):
            link_text = msg.text.strip()[len(prefix):].strip()

            def _upd(d, lt=link_text):
                d['official_link'] = lt
            update_admin_data(_upd)
            reply_rich_text(msg, f'{ce('check')} تم حفظ الرابط الرسمي\\.', parse_mode='MarkdownV2')
            return
    ADMIN_STATE[msg.from_user.id] = {'action': 'official_link_pending'}
    reply_rich_text(msg, f'{ce('link2')} *ابعت الرابط اللي عايز تحفظه\\.*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.from_user and ADMIN_STATE.get(m.from_user.id, {}).get('action') == 'official_link_pending' and m.text and (not m.text.startswith('/')))
def cmd_receive_official_link(msg):

    def _upd(d, lt=msg.text.strip()):
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        d['official_link'] = lt
    update_admin_data(_upd)
    ADMIN_STATE.pop(msg.from_user.id, None)
    reply_rich_text(msg, f'{ce('check')} تم حفظ الرابط الرسمي\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'انشاء رابط')
def cmd_create_group_link(msg):
    if not require_group_admin(msg):
        return
    try:
        try:
            old = bot.export_chat_invite_link(msg.chat.id)
            bot.revoke_chat_invite_link(msg.chat.id, old)
        except Exception:
            pass
        link = bot.create_chat_invite_link(msg.chat.id).invite_link
        reply_rich_text(msg, f'{ce('link2')} *تم إنشاء رابط جديد:*\n{esc(link)}', parse_mode='MarkdownV2')
    except Exception as e:
        reply_rich_text(msg, f'{ce('warn')} تعذر إنشاء رابط: `{esc(str(e))}`', parse_mode='MarkdownV2')

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() == 'مسح الرابط')
def cmd_clear_link(msg):
    if is_group(msg):
        if not require_group_admin(msg):
            return
        try:
            link = bot.export_chat_invite_link(msg.chat.id)
            bot.revoke_chat_invite_link(msg.chat.id, link)
            reply_rich_text(msg, f'{ce('check')} تم إلغاء رابط المجموعة الحالي\\.', parse_mode='MarkdownV2')
        except Exception as e:
            reply_rich_text(msg, f'{ce('warn')} تعذر إلغاء الرابط: `{esc(str(e))}`', parse_mode='MarkdownV2')
    else:
        if not _has_channel_rank(msg.from_user.id):
            return

        def _upd(d):
            d['official_link'] = None
        update_admin_data(_upd)
        reply_rich_text(msg, f'{ce('check')} تم مسح الرابط الرسمي\\.', parse_mode='MarkdownV2')

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('اضف امر '))
def cmd_add_command_alias(msg):
    if not require_group_admin(msg):
        return
    body = msg.text.strip()[len('اضف امر '):].strip()
    if '=' not in body:
        reply_rich_text(msg, f'{ce('triangle')} *الصيغة:* `اضف امر <الكلمة> = <الرد>`\\.', parse_mode='MarkdownV2')
        return
    trigger, response = body.split('=', 1)
    trigger, response = (trigger.strip(), response.strip())
    if not trigger or not response:
        reply_rich_text(msg, f'{ce('triangle')} *الصيغة:* `اضف امر <الكلمة> = <الرد>`\\.', parse_mode='MarkdownV2')
        return
    group_replies.setdefault(msg.chat.id, {})[trigger] = {'type': 'exact', 'response': response}
    _persist_group_replies(msg.chat.id)
    reply_rich_text(msg, f'{ce('check')} تم إضافة الأمر *{esc(trigger)}*\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and (m.text.strip() == 'ضع الترحيب' or m.text.strip().startswith('ضع الترحيب ')))
def cmd_set_welcome_alias(msg):
    return cmd_set_welcome_guide(msg)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip().startswith('ضع قوانين '))
def cmd_set_rules_alias(msg):
    if not require_group_admin(msg):
        return
    rules_text = msg.text.strip()[len('ضع قوانين '):].strip()
    group_rules[msg.chat.id] = esc(rules_text)
    reply_rich_text(msg, f'{ce('check')} تم حفظ القوانين\\.', parse_mode='MarkdownV2')

def settings_menu_text():
    return f'{SEP}\n{ce('cogwheel')} *قائمة أوامر الاعدادات*\n{SEP}\n\n{ce('eyes')} *أوامر رؤية الاعدادات:*\n\n{ce('link2')} الرابط\n{ce('medal')} المالكين\n{ce('trophy')} المالكين الاساسين\n{ce('sparkles')} المنشئين\n{ce('cogwheel')} الادمنيه \\/ المدراء\n{ce('diamond')} المميزين\n{ce('ban_on')} المحظورين\n{ce('feather')} القوانين\n{ce('mute_on')} المكتومين\n{ce('graph')} معلوماتي\n{ce('pack_shield_1')} الحمايه\n{ce('cogwheel')} الاعدادات\n{ce('pack_group_1')} المجموعه\n\n{ce('feather')} *أوامر وضع الاعدادات:*\n\n{ce('person_add')} اضف رابط \\(بخاص البوت\\)\n{ce('trash')} مسح الرابط\n{ce('link2')} انشاء رابط\n{ce('party')} ضع الترحيب\n{ce('feather')} ضع قوانين\n{ce('link2')} ضـع رابط\n{ce('chat')} اضف امر\n{ce('info_box')} تعيين الايدي\n{ce('globe2')} اضف قناه \\(باليوزر ، بالايدي\\)\n{ce('trash')} حذف قناه \\(باليوزر ، بالايدي\\)\n{SEP}'

def settings_menu_markup():
    mk = types.InlineKeyboardMarkup(row_width=2)
    mk.row(dbtn('المالكين الاساسين', 'trophy', callback_data='cset_main_owners'), dbtn('المالكين', 'medal', callback_data='cset_owners'))
    mk.row(dbtn('المنشئين', 'sparkles', callback_data='cset_creators'), dbtn('الادمنيه', 'cogwheel', callback_data='cset_admins'))
    mk.row(dbtn('المميزين', 'diamond', callback_data='cset_premium'), dbtn('معلوماتي', 'graph', callback_data='cset_myinfo'))
    mk.row(dbtn('اوامر الحمايه', 'shield', callback_data='menu_protect'))
    mk.row(dbtn('اغلاق', 'redx', callback_data='menu_close'))
    return mk

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('الاعدادات', 'الاعدادت'))
def cmd_settings_menu(msg):
    reply_rich_text(msg, settings_menu_text(), reply_markup=settings_menu_markup(), parse_mode='MarkdownV2')

@bot.callback_query_handler(func=lambda c: c.data.startswith('cset_'))
def cb_settings_menu(call):
    d = call.data
    cid = call.message.chat.id
    mid = call.message.message_id
    answer_callback_no_emoji(call.id)
    if d == 'cset_myinfo':
        u = call.from_user
        rank_name = rank_display_name(get_user_rank_key(u.id))
        txt = f'{ce('graph')} *معلوماتي*\n{SEP}\n{ce('eyes')} *الاسم:* {esc(u.first_name or '')}\n{ce('info_box')} *الآيدي:* `{u.id}`\n{ce('medal')} *رتبتك في البوت:* {esc(rank_name)}'
        safe_edit(cid, mid, txt, back_settings_btn())
        return
    tier = d[len('cset_'):]
    if tier in RANK_META:
        safe_edit(cid, mid, _rank_list_text(tier), back_settings_btn())

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def back_settings_btn():
    mk = types.InlineKeyboardMarkup(row_width=1)
    mk.row(dbtn('رجوع للاعدادات', 'cogwheel', callback_data='cset_back'))
    return mk

@bot.callback_query_handler(func=lambda c: c.data == 'cset_back')
def cb_settings_back(call):
    answer_callback_no_emoji(call.id)
    safe_edit(call.message.chat.id, call.message.message_id, settings_menu_text(), settings_menu_markup())
_ENT_DATA_FILE = os.path.join(BASE_DIR, 'entertainment_data.json')
_ENT_LOCK = threading.RLock()
_ENT_RANKS = {'هطف': ('الهطوف', '🤪'), 'بثر': ('البثرين', '😈'), 'حمار': ('الحمير', '🐴'), 'كلب': ('الكلاب', '🐶'), 'كلبه': ('الكلبات', '🐕'), 'عتوي': ('العتوين', '🐱'), 'عتويه': ('العتويات', '🐈'), 'لحجي': ('اللحوج', '🗣️'), 'لحجيه': ('اللحجيات', '💬'), 'خروف': ('الخرفان', '🐑'), 'خفيفه': ('الخفيفات', '😂'), 'خفيف': ('الخفيفين', '😎'), 'بقلبي': ('بقلبي', '❤️')}

def _ent_default():
    return {'groups': {}, 'global_ranks': {}, 'marriages': {}, 'proposals': {}, 'settings': {'global_enabled': True}, 'polls': {}}

def _ent_load():
    try:
        with open(_ENT_DATA_FILE, 'r', encoding='utf-8') as f:
            d = json.load(f)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        base = _ent_default()
        base.update(d)
        return base
    except Exception:
        return _ent_default()

def _ent_save(d):
    tmp = _ENT_DATA_FILE + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=2)
    os.replace(tmp, _ENT_DATA_FILE)

def _ent_update(fn):
    with _ENT_LOCK:
        d = _ent_load()
        result = fn(d)
        _ent_save(d)
        return result

def _ent_enabled(chat_id, global_mode=False):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    with _ENT_LOCK:
        d = _ent_load()
        if global_mode:
            return d.get('settings', {}).get('global_enabled', True)
        return d.get('groups', {}).get(str(chat_id), {}).get('enabled', True)

def _ent_target(msg):
    if msg.reply_to_message and msg.reply_to_message.from_user:
        return msg.reply_to_message.from_user
    parts = (msg.text or '').split()
    if len(parts) > 1 and parts[-1].lstrip('-').isdigit():

        class _U:
            pass
        u = _U()
        u.id = int(parts[-1])
        u.first_name = str(u.id)
        u.username = ''
        return u
    return msg.from_user

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _ent_display(user):
    name = getattr(user, 'first_name', None) or getattr(user, 'username', None) or str(user.id)
    return f'[{esc(str(name))}](tg://user?id={user.id})'

def _ent_can_manage(msg):
    return is_developer(msg.from_user.id) or (is_group(msg) and is_chat_admin(msg.chat.id, msg.from_user.id))

def _ent_rank_key(text):
    raw = (text or '').strip().split()
    if len(raw) < 2:
        return None
    key = raw[1].strip()
    if key == 'من':
        return None
    return key if key in _ENT_RANKS else None

def _ent_rank_text(chat_id, global_mode=False):
    with _ENT_LOCK:
        d = _ent_load()
        source = d.get('global_ranks', {}) if global_mode else d.get('groups', {}).get(str(chat_id), {}).get('ranks', {})
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    rows = []
    for uid, ranks in source.items():
        label = '، '.join((f'{_ENT_RANKS.get(r, (r, '🏷️'))[1]} {_ENT_RANKS.get(r, (r, '🏷️'))[0]}' for r in ranks))
        rows.append(f'• [{esc(str(uid))}](tg://user?id={uid}) — {label}')
    scope = 'العامة' if global_mode else 'القروب'
    return f'✨ *رتب التسلية {scope}*\n{SEP}\n' + ('\n'.join(rows) if rows else '_لا توجد رتب مسجلة حتى الآن_\\.')

def _ent_menu():
    return '🎉 *منيو زوجني والتسلية*\n' + SEP + '\n\n💍 *الزواج:*\n• `تتزوجني` بالرد على الشخص\n• `زواج` لقبول الطلب\n• `طلاق` لإنهاء الزواج\n• `زوجي` أو `زوجتي` لعرض الشريك\n\n🏷️ *الرتب:*\n• `رفع هطف` أو `تنزيل هطف` بالرد\n• `رفع بقلبي` أو `تنزيل من قلبي`\n• `رتب التسليه` لعرض الرتب'

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('زوجني', 'منيو زوجني'))
def _ent_menu_handler(msg):
    reply_rich_text(msg, _ent_menu(), parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and (m.text.strip().startswith('رفع ') or m.text.strip().startswith('تنزيل ')))
def _ent_rank_handler(msg):
    if not is_group(msg):
        return
    if not _ent_can_manage(msg):
        return
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    text = msg.text.strip()
    is_add = text.startswith('رفع ')
    if text.startswith('رفع عام'):
        if not _ent_can_manage(msg):
            return
        target = _ent_target(msg)
        parts = text.split(maxsplit=2)
        custom = parts[2].strip() if len(parts) > 2 else 'مميز'

        def add_global(d):
            ranks = d.setdefault('global_ranks', {}).setdefault(str(target.id), [])
            if custom not in ranks:
                ranks.append(custom)
        _ent_update(add_global)
        reply_rich_text(msg, f'🌐 *تم رفع رتبة عامة* `{esc(custom)}` *لـ* {_ent_display(target)}', parse_mode='MarkdownV2')
        return
    if text == 'رفع بقلبي':
        key = 'بقلبي'
    elif text == 'تنزيل من قلبي':
        key = 'بقلبي'
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        is_add = False
    else:
        key = _ent_rank_key(text)
    if not key:
        reply_rich_text(msg, '🏷️ استخدم: `رفع هطف` أو `تنزيل هطف` بالرد على العضو\\.', parse_mode='MarkdownV2')
        return
    target = _ent_target(msg)
    cid = str(msg.chat.id)
    uid = str(target.id)

    def upd(d):
        group = d.setdefault('groups', {}).setdefault(cid, {'enabled': True, 'ranks': {}})
        ranks = group.setdefault('ranks', {}).setdefault(uid, [])
        if is_add:
            if key not in ranks:
                ranks.append(key)
            return True
        if key in ranks:
            ranks.remove(key)
        if not ranks:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            group['ranks'].pop(uid, None)
        return False
    added = _ent_update(upd)
    action = 'رفع' if is_add else 'تنزيل'
    badge = _ENT_RANKS[key][1]
    reply_rich_text(msg, f'{badge} *تم {action} رتبة* `{esc(_ENT_RANKS[key][0])}` *لـ* {_ent_display(target)}', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('رتب التسليه', 'رتب التسلية', 'رتب التسليه عام', 'رتب التسلية عام', 'مسح رتب التسليه', 'مسح رتب التسلية'))
def _ent_rank_commands(msg):
    text = msg.text.strip()
    global_mode = text.endswith('عام')
    if text.startswith('رتب'):
        reply_rich_text(msg, _ent_rank_text(msg.chat.id, global_mode), parse_mode='MarkdownV2')
        return
    if not _ent_can_manage(msg):
        return

    def upd(d):
        if global_mode:
            d['global_ranks'] = {}
        else:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            d.setdefault('groups', {}).setdefault(str(msg.chat.id), {'enabled': True, 'ranks': {}})['ranks'] = {}
    _ent_update(upd)
    reply_rich_text(msg, '🧹 *تم مسح رتب التسلية بنجاح*\\.', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تعطيل التسليه', 'تعطيل التسلية', 'تفعيل التسليه', 'تفعيل التسلية'))
def _ent_toggle(msg):
    if not is_group(msg) or not _ent_can_manage(msg):
        return
    enabled = msg.text.strip().startswith('تفعيل')
    _ent_update(lambda d: d.setdefault('groups', {}).setdefault(str(msg.chat.id), {'enabled': True, 'ranks': {}}).update({'enabled': enabled}))
    reply_rich_text(msg, '✅ *تم تفعيل التسلية*' if enabled else '🛑 *تم تعطيل التسلية*', parse_mode='MarkdownV2')

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('تتزوجني', 'زواج', 'طلاق', 'زوجي', 'زوجتي'))
def _ent_marriage_handler(msg):
    text = msg.text.strip()
    cid = str(msg.chat.id)
    uid = str(msg.from_user.id)
    if text == 'تتزوجني':
        target = _ent_target(msg)
        if target.id == msg.from_user.id:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            reply_rich_text(msg, '💔 لا يمكنك الزواج من نفسك\\.', parse_mode='MarkdownV2')
            return
        _ent_update(lambda d: d.setdefault('proposals', {}).update({f'{cid}:{target.id}': uid}))
        reply_rich_text(msg, f'💍 {_ent_display(msg.from_user)} يطلب الزواج من {_ent_display(target)}\\.\n❤️ اكتب *زواج* بالرد لقبول الطلب', parse_mode='MarkdownV2')
        return
    with _ENT_LOCK:
        d = _ent_load()
        marriages = d.setdefault('marriages', {})
        partner = marriages.get(f'{cid}:{uid}')
    if text in ('زوجي', 'زوجتي'):
        if partner:
            pname = esc(str(partner.get('name', partner.get('id'))))
            reply_rich_text(msg, f'💞 شريكك هو: [{pname}](tg://user?id={partner['id']})', parse_mode='MarkdownV2')
        else:
            reply_rich_text(msg, '💔 لا يوجد زواج مسجل لك حاليًا\\.', parse_mode='MarkdownV2')
        return
    if text == 'طلاق':

        def divorce(d):
            mar = d.setdefault('marriages', {})
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            old = mar.pop(f'{cid}:{uid}', None)
            if old:
                mar.pop(f'{cid}:{old['id']}', None)
            return old
        old = _ent_update(divorce)
        reply_rich_text(msg, '💔 *تم الطلاق وحذف الزواج*' if old else 'ℹ️ لا يوجد زواج مسجل لك\\.', parse_mode='MarkdownV2')
        return
    key = f'{cid}:{uid}'
    with _ENT_LOCK:
        d = _ent_load()
        proposer = d.get('proposals', {}).get(key)
    if not proposer:
        reply_rich_text(msg, '💍 لا يوجد طلب زواج موجه لك\\.', parse_mode='MarkdownV2')
        return

    def marry(d):
        d.setdefault('proposals', {}).pop(key, None)
        mar = d.setdefault('marriages', {})
        a = {'id': proposer, 'name': proposer}
        b = {'id': uid, 'name': msg.from_user.first_name or uid}
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        mar[f'{cid}:{proposer}'] = b
        mar[key] = a
    _ent_update(marry)
    reply_rich_text(msg, '💍❤️ *تم الزواج بنجاح* — بارك الله لكما\\!', parse_mode='MarkdownV2')
TIKTOK_COOKIES_FILE = os.environ.get('TIKTOK_COOKIES_FILE', os.path.join(BASE_DIR, 'tiktok_cookies.txt'))
_TT_UA_POOL = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36', 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Safari/537.36', 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (Linux; Android 14; SM-G991B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/127.0.0.0 Mobile Safari/537.36')
_TT_API_HOSTNAMES = (None, 'api19-normal-c-useast1a.tiktokv.com', 'api22-normal-c-useast2a.tiktokv.com')

def _tt_common_headers():
    return {'User-Agent': random.choice(_TT_UA_POOL), 'Referer': 'https://www.tiktok.com/', 'Accept-Language': 'en-US,en;q=0.9,ar;q=0.8'}
_TT_FAIL_STATE = {'fails': 0, 'until': 0.0}

def _tt_extract_info(url, download, base_opts=None, timeout_budget=None):
    base_opts = dict(base_opts or {})
    # Replace any inherited TikTok extractor arguments with the requested settings.
    extractor_args = dict(base_opts.get('extractor_args') or {})
    extractor_args['tiktok'] = {
        'api_hostname': 'api16-normal-c-useast1a.tiktokv.com',
        'app_info': '7355728856979392262',
    }
    base_opts['extractor_args'] = extractor_args
    if time.time() < _TT_FAIL_STATE['until'] and ('/tag/' in url or '/search' in url or '/discover' in url):
        logger.warning('TikTok extractor temporarily paused after repeated failures: %s', url)
        return None
    try:
        result = _tt_extract_info_inner(url, download, base_opts, timeout_budget)
        _TT_FAIL_STATE['fails'] = 0
        return result
    except Exception as exc:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if 'No working app info' in str(exc):
            _TT_FAIL_STATE['fails'] += 1
            if _TT_FAIL_STATE['fails'] >= 2:
                _TT_FAIL_STATE['until'] = time.time() + 1800
        logger.warning('TikTok extraction failed; skipping this item: %s', str(exc)[:300])
        return None

def _tt_extract_info_inner(url, download, base_opts=None, timeout_budget=None):
    """بديل موحّد لـ yt_dlp.YoutubeDL(...).extract_info بيرفع احتمال النجاح:
    - هيدرز متجددة (User-Agent/Referer/Accept-Language) بدل هيدر ثابت واحد.
    - كوكيز تيك توك لو ملف TIKTOK_COOKIES_FILE موجود وصالح.
    - تجربة أكتر من api_hostname بديل بدل ما نوقف على أول محاولة فاشلة.
    بيرجع الـ info لو أي محاولة نجحت، وإلا بيرفع آخر استثناء حصل."""
    try:
        import yt_dlp
    except ImportError:
        _ensure_pkg('yt-dlp', 'yt_dlp')
        import yt_dlp
    last_err = None
    start = time.time()
    for host in _TT_API_HOSTNAMES:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if timeout_budget is not None and time.time() - start >= timeout_budget:
            break
        opts = dict(base_opts or {})
        opts.setdefault('sleep_requests', 2)
        opts.setdefault('max_sleep_interval', 5)
        extractor_args = dict(opts.get('extractor_args') or {})
        tiktok_args = dict(extractor_args.get('tiktok') or {})
        # Preserve the API hostname and app_info supplied by _tt_extract_info.
        tiktok_args.setdefault('device_id', '7312345678901234567')
        extractor_args['tiktok'] = tiktok_args
        opts['extractor_args'] = extractor_args
        headers = {**_tt_common_headers(), **(opts.get('http_headers') or {})}
        headers.setdefault('User-Agent', 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36')
        opts['http_headers'] = headers
        if TIKTOK_COOKIES_FILE and os.path.isfile(TIKTOK_COOKIES_FILE) and _cookie_file_valid(TIKTOK_COOKIES_FILE):
            opts['cookiefile'] = TIKTOK_COOKIES_FILE
        elif os.path.isfile(os.path.join(BASE_DIR, 'cookies.txt')) and _cookie_file_valid(os.path.join(BASE_DIR, 'cookies.txt')):
            opts['cookiefile'] = os.path.join(BASE_DIR, 'cookies.txt')
        else:
            opts.pop('cookiefile', None)
        if host:
            extractor_args = dict(opts.get('extractor_args') or {})
            tiktok_args = dict(extractor_args.get('tiktok') or {})
            tiktok_args['api_hostname'] = [host]
            extractor_args['tiktok'] = tiktok_args
            opts['extractor_args'] = extractor_args
        try:
            with yt_dlp.YoutubeDL(opts) as ydl:
                return ydl.extract_info(url, download=download)
        except Exception as e:
            last_err = e
            continue
    raise last_err or RuntimeError('تعذر تنفيذ طلب تيك توك (كل المحاولات فشلت)')
_EDIT_MAX_DURATION = 75

def _ffprobe_video_meta(path):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """يرجّع (duration_seconds, width, height) لملف فيديو عن طريق ffprobe.
    بيرجع (0, 0, 0) لو ffprobe مش موجود أو الملف مش مقروء — تليجرام وقتها
    هيحدد القيم بنفسه (زي القديم بالظبط، مفيش كسر لحاجة)."""
    if not shutil.which('ffprobe'):
        return (0, 0, 0)
    try:
        proc = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-show_entries', 'format=duration', '-of', 'json', path], capture_output=True, text=True, timeout=15)
        data = json.loads(proc.stdout or '{}')
        streams = data.get('streams') or []
        width = int((streams[0] if streams else {}).get('width') or 0)
        height = int((streams[0] if streams else {}).get('height') or 0)
        duration = float((data.get('format') or {}).get('duration') or 0)
        return (int(duration), width, height)
    except Exception:
        return (0, 0, 0)

def _make_video_thumb(path):
    """يستخرج صورة مصغّرة (JPEG) من نص ثانية بالفيديو — عشان تليجرام يعرض
    معاينة فورية بدل مربع أسود لحد ما الفيديو يتحمّل كامل. بيرجع مسار
    الصورة أو None لو فشل (بدون ما يوقف الإرسال، المعاينة تكميلية بس)."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not shutil.which('ffmpeg'):
        return None
    thumb_path = os.path.splitext(path)[0] + '_thumb.jpg'
    try:
        proc = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '00:00:00.5', '-i', path, '-vframes', '1', '-vf', 'scale=320:-2', thumb_path], capture_output=True, timeout=20)
        if proc.returncode == 0 and os.path.exists(thumb_path) and (os.path.getsize(thumb_path) > 0):
            return thumb_path
    except Exception:
        pass
    return None

def _trim_video_if_needed(path, max_seconds=_EDIT_MAX_DURATION):
    """لو مدة الفيديو أطول من max_seconds بنقصه لأول max_seconds ثانية —
    ده اللي بيمنع تحديدًا مشكلة ملف ضخم (100-200+ MB) بيتعلّق في الرفع، لو
    نتيجة البحث (خصوصًا خطة يوتيوب البديلة) جابت فيديو طويل مش مقطع قصير."""
    duration, _w, _h = _ffprobe_video_meta(path)
    if not duration or duration <= max_seconds or (not shutil.which('ffmpeg')):
        return path
    trimmed = os.path.splitext(path)[0] + '_trim.mp4'
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        proc = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-t', str(max_seconds), '-c', 'copy', trimmed], capture_output=True, timeout=60)
        if proc.returncode != 0 or not os.path.exists(trimmed) or os.path.getsize(trimmed) <= 0:
            proc = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', path, '-t', str(max_seconds), '-c:v', 'libx264', '-preset', 'fast', '-crf', '26', '-c:a', 'aac', '-b:a', '128k', trimmed], capture_output=True, timeout=120)
        if proc.returncode == 0 and os.path.exists(trimmed) and (os.path.getsize(trimmed) > 0):
            try:
                os.remove(path)
            except OSError:
                pass
            return trimmed
    except Exception as e:
        log_err('trim_video_if_needed', e)
    return path

def _send_video_with_preview(chat_id, path, **kwargs):
    """يبعت فيديو مع مدة/أبعاد/صورة مصغّرة صحيحة و supports_streaming=True
    عشان تليجرام يعرضه ويشغّله فورًا زي أي فيديو عادي بدل ما يوريه 0:00
    ويستنى تحميل الملف كامل الأول. أي kwargs زيادة (caption/reply_markup)
    بتتمرر زي ما هي لـ send_rich_media_video."""
    duration, width, height = _ffprobe_video_meta(path)
    thumb_path = _make_video_thumb(path)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    thumb_file = None
    try:
        if thumb_path:
            thumb_file = open(thumb_path, 'rb')
        with open(path, 'rb') as video:
            return send_rich_media_video(chat_id, video, duration=duration or None, width=width or None, height=height or None, supports_streaming=True, thumb=thumb_file, **kwargs)
    finally:
        if thumb_file:
            thumb_file.close()
        if thumb_path and os.path.exists(thumb_path):
            try:
                os.remove(thumb_path)
            except OSError:
                pass
_TIKTOK_COMMAND_RE = re.compile('^/?(?:تحميل\\s+)?تيك\\s*توك(?:\\s+(صوت|فيديو))?\\s+(https?://\\S+)$', re.I)
_TIKTOK_URL_RE = re.compile('https?://(?:www\\.|vm\\.|vt\\.)?tiktok\\.com/\\S+', re.I)
_TIKTOK_ACTIVE = set()
_TIKTOK_LOCK = threading.Lock()

def _tiktok_parse(text):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    m = _TIKTOK_COMMAND_RE.match((text or '').strip())
    if not m:
        return None
    mode = (m.group(1) or 'فيديو').lower()
    return ('audio' if mode == 'صوت' else 'video', m.group(2))

def _tiktok_filename(path):
    return os.path.basename(path) if path else 'TikTok'

def _play_tiktok_url(chat_id, url, requested_by, reply_to_message_id=None):
    """ينزّل صوت رابط تيك توك ويشغّله مباشرةً في الاتصال عبر الحساب المساعد."""
    key = f'{chat_id}:{requested_by.id}'
    with _TIKTOK_LOCK:
        if key in _TIKTOK_ACTIVE:
            send_rich_text(chat_id, '⏳ لديك طلب تيك توك قيد التنفيذ بالفعل\\.', parse_mode='MarkdownV2')
            return
        _TIKTOK_ACTIVE.add(key)

    path = None
    playback_started = False
    wait = None
    try:
        kw = {'reply_to_message_id': reply_to_message_id} if reply_to_message_id else {}
        wait = send_rich_text(chat_id, f'{ce('loading')} جاري تحميل صوت تيك توك وتجهيزه للتشغيل في الاتصال\\.\\.\\.', parse_mode='MarkdownV2', **kw)

        data = load_admin_data()
        assistant_slot = 'channel' if _is_channel_chat(chat_id) else 'group'
        required_session = data.get('assistant2_session') if assistant_slot == 'channel' else data.get('assistant_session')
        if not required_session:
            edit_rich_text('الحساب المساعد الخاص بهذا النوع من المحادثات غير مفعّل! فعّله من /admin أولاً.', chat_id, wait.message_id)
            return

        os.makedirs(os.path.join(BASE_DIR, 'downloads'), exist_ok=True)
        stamp = hashlib.sha256(f'tiktok-play:{chat_id}:{requested_by.id}:{time.time()}'.encode()).hexdigest()[:12]
        outtmpl = os.path.join(BASE_DIR, 'downloads', f'tiktok_play_{stamp}.%(ext)s')
        opts = {
            'outtmpl': outtmpl,
            'noplaylist': True,
            'quiet': True,
            'no_warnings': True,
            'restrictfilenames': True,
            'socket_timeout': 60,
            'retries': 5,
            'fragment_retries': 5,
            'extractor_retries': 3,
            'concurrent_fragment_downloads': 2,
            'format': 'bestaudio/best',
            'writethumbnail': False,
            'postprocessors': [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}],
        }
        info = _tt_extract_info(url, download=True, base_opts=opts, timeout_budget=210)
        if not info:
            raise RuntimeError('تعذر استخراج صوت رابط تيك توك؛ جرّب رابطاً آخر أو أعد المحاولة.')

        title = (info.get('title') or 'TikTok Audio')[:180]
        downloads_dir = os.path.join(BASE_DIR, 'downloads')
        candidates = [
            os.path.join(downloads_dir, name)
            for name in os.listdir(downloads_dir)
            if stamp in name and os.path.isfile(os.path.join(downloads_dir, name))
        ]
        candidates.sort(key=lambda p: os.path.splitext(p)[1].lower() != '.mp3')
        path = next((p for p in candidates if os.path.getsize(p) > 0), None)
        if not path:
            raise RuntimeError('اكتمل طلب تيك توك لكن لم يتم العثور على ملف الصوت الناتج.')

        try:
            assistant_play(chat_id, path, title=title, cleanup_source=True)
            playback_started = True
        except AssistantBannedError as exc:
            raise RuntimeError(f'الحساب المساعد محظور أو مقيّد في هذه المجموعة: {exc}') from exc

        duration = int(info.get('duration') or 0)
        _NOW_PLAYING.setdefault(chat_id, {}).update({
            'requested_by': requested_by.id,
            'query': title,
            'duration': duration,
        })
        try:
            bot.delete_message(chat_id, wait.message_id)
        except Exception:
            pass
        _send_now_playing_panel(chat_id, title, duration, requested_by.first_name or 'عضو', requester_id=requested_by.id)
        _notify_admin_play(chat_id, title, 'تيك توك', 'TikTok')
    except Exception as exc:
        log_err('play_tiktok_url', exc)
        if wait:
            try:
                edit_rich_text(f'🚫 تعذر تشغيل رابط تيك توك\\.\\n{esc(str(exc)[:300])}', chat_id, wait.message_id, parse_mode='MarkdownV2')
            except Exception:
                pass
        else:
            send_rich_text(chat_id, '🚫 تعذر تشغيل رابط تيك توك حاليًا\\.', parse_mode='MarkdownV2')
    finally:
        if path and not playback_started:
            try:
                os.remove(path)
            except OSError:
                pass
        with _TIKTOK_LOCK:
            _TIKTOK_ACTIVE.discard(key)

def _do_tiktok_download(msg, mode, url, status_message):
    actor = getattr(msg, 'from_user', None)
    actor_id = getattr(actor, 'id', None) or getattr(getattr(msg, 'sender_chat', None), 'id', None) or msg.chat.id
    key = f'{msg.chat.id}:{actor_id}'
    with _TIKTOK_LOCK:
        if key in _TIKTOK_ACTIVE:
            reply_rich_text(msg, '⏳ لديك تحميل تيك توك قيد التنفيذ بالفعل\\.', parse_mode='MarkdownV2')
            return
        _TIKTOK_ACTIVE.add(key)
    path = None
    try:
        if contains_explicit_content(url):
            reply_explicit_blocked(msg)
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            return
        os.makedirs(os.path.join(BASE_DIR, 'downloads'), exist_ok=True)
        stamp = hashlib.sha256(f'{msg.chat.id}:{msg.message_id}:{time.time()}'.encode()).hexdigest()[:12]
        outtmpl = os.path.join(BASE_DIR, 'downloads', f'tiktok_{stamp}.%(ext)s')
        common = {'outtmpl': outtmpl, 'noplaylist': True, 'quiet': True, 'no_warnings': True, 'restrictfilenames': True, 'socket_timeout': 60, 'retries': 5, 'fragment_retries': 5, 'extractor_retries': 3, 'concurrent_fragment_downloads': 2, 'buffersize': 1024 * 64, 'http_chunk_size': 10 * 1024 * 1024}
        if mode == 'audio':
            opts = dict(common)
            opts.update({'format': 'bestaudio/best', 'writethumbnail': False, 'postprocessors': [{'key': 'FFmpegExtractAudio', 'preferredcodec': 'mp3', 'preferredquality': '192'}]})
        else:
            opts = dict(common)
            opts.update({'format': 'download_addr/bestvideo[height<=1080]+bestaudio/best[height<=1080]', 'format_sort': ['res:1080', 'fps', 'codec:h264', 'size'], 'merge_output_format': 'mp4'})
        info = _tt_extract_info(url, download=True, base_opts=opts, timeout_budget=210)
        if not info:
            return None
        title = (info.get('title') or 'TikTok')[:180]
        downloads_dir = os.path.join(BASE_DIR, 'downloads')
        ext_priority = ('.mp3',) if mode == 'audio' else ('.mp4',)
        candidates = [os.path.join(downloads_dir, f) for f in os.listdir(downloads_dir) if stamp in f]
        candidates.sort(key=lambda p: os.path.splitext(p)[1] not in ext_priority)
        for candidate in candidates:
            if os.path.isfile(candidate) and os.path.getsize(candidate) > 0:
                path = candidate
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                break
        if not path:
            raise RuntimeError('لم يتم العثور على الملف بعد التحميل')
        try:
            bot.delete_message(msg.chat.id, status_message.message_id)
        except Exception:
            pass
        caption = f'🎵 {esc(title)}' if mode == 'audio' else f'🎬 {esc(title)}'
        if mode == 'audio':
            with open(path, 'rb') as media:
                send_rich_media_audio(msg.chat.id, media, caption=caption, parse_mode='MarkdownV2', title=title[:64])
        else:
            _send_video_with_preview(msg.chat.id, path, caption=caption, parse_mode='MarkdownV2')
    except Exception as e:
        log_err('tiktok_download', e)
        try:
            edit_rich_text(f'🚫 تعذر تحميل تيك توك\\.\\n`{esc(str(e)[:300])}`', msg.chat.id, status_message.message_id, parse_mode='MarkdownV2')
        except Exception:
            reply_rich_text(msg, '🚫 تعذر تحميل رابط تيك توك حاليًا\\.', parse_mode='MarkdownV2')
    finally:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if path:
            try:
                os.remove(path)
            except Exception:
                pass
        with _TIKTOK_LOCK:
            _TIKTOK_ACTIVE.discard(key)

@bot.message_handler(func=lambda m: bool(m.text and _tiktok_parse(m.text)))
def _tiktok_command_handler(msg):
    parsed = _tiktok_parse(msg.text)
    if not parsed:
        return
    mode, url = parsed
    status = reply_rich_text(msg, '⏳ *جاري تحميل رابط تيك توك\\.\\.\\.*', parse_mode='MarkdownV2')
    threading.Thread(target=_do_tiktok_download, args=(msg, mode, url, status), daemon=True, name='tiktok-download').start()

@bot.channel_post_handler(func=lambda m: bool(m.text and _tiktok_parse(m.text)))
def _tiktok_channel_post_handler(msg):
    parsed = _tiktok_parse(msg.text)
    if not parsed:
        return
    mode, url = parsed
    status = send_rich_text(msg.chat.id, '⏳ *جاري تحميل رابط تيك توك\\.\\.\\.*', parse_mode='MarkdownV2')
    threading.Thread(target=_do_tiktok_download, args=(msg, mode, url, status), daemon=True, name='tiktok-channel-download').start()
_TT_MEME_DIR = os.path.join(BASE_DIR, 'tiktok_memes')
_TT_MEME_INDEX_FILE = os.path.join(BASE_DIR, 'tiktok_memes_index.json')
_TT_MEME_TAGS = ('ميمز_مصرية', 'كوميديا_مصرية', 'ضحك_مصري', 'اسكتشات_مصرية', 'مواقف_مصرية', 'ترندات_مصرية', 'نكت_مصرية', 'كوميديا_عربية')
_TT_MEME_MAX_FILES = 30
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
_TT_MEME_MAX_BYTES = 700 * 1024 * 1024
_TT_MEME_INTERVAL = 90
_TT_MEME_WORKER_STARTED = False
_TT_MEME_WORKER_LOCK = threading.Lock()
_TT_MEME_INDEX_LOCK = threading.RLock()
_TT_MEME_ENABLED = True
_MEME_SEARCHES = ('مقاطع مضحكة مصرية شورتس', 'فيديوهات مضحكة مصرية', 'كوميديا مصرية ريلز', 'مواقف مضحكة مصر شورت', 'نكت مصرية مضحكة شورتس', 'مقلب مصري مضحك', 'ضحك مصري ترند شورتس', 'funny Egyptian moments shorts', 'Egyptian comedy sketch shorts', 'arabic funny fails shorts')
_MEME_MIN_VIEWS = 100000
_MEME_MAX_DURATION = 60

def _tt_meme_load_index():
    try:
        with open(_TT_MEME_INDEX_FILE, 'r', encoding='utf-8') as fh:
            data = json.load(fh)
        return data if isinstance(data, list) else []
    except Exception:
        return []

def _tt_meme_save_index(items):
    tmp = _TT_MEME_INDEX_FILE + '.tmp'
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    with open(tmp, 'w', encoding='utf-8') as fh:
        json.dump(items, fh, ensure_ascii=False, indent=2)
    os.replace(tmp, _TT_MEME_INDEX_FILE)

def _tt_meme_prune():
    os.makedirs(_TT_MEME_DIR, exist_ok=True)
    with _TT_MEME_INDEX_LOCK:
        items = [x for x in _tt_meme_load_index() if os.path.exists(x.get('path', ''))]
        items.sort(key=lambda x: x.get('created', 0), reverse=True)
        total = 0
        keep = []
        for item in items:
            path = item.get('path', '')
            try:
                size = os.path.getsize(path)
            except OSError:
                continue
            if len(keep) >= _TT_MEME_MAX_FILES or total + size > _TT_MEME_MAX_BYTES:
                try:
                    os.remove(path)
                except OSError:
                    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                    pass
                continue
            total += size
            keep.append(item)
        _tt_meme_save_index(keep)
        return keep

def _tt_meme_extract_entries(tags=None, timeout_budget=30):
    """بيجرب أكتر من هاشتاج (بدل واحد بس) — لو هاشتاج معين مرجعش نتايج أو
    وقع، بنكمل على اللي بعده بدل ما نرجع فاضي على طول ونضيع الدورة كلها."""
    pool = list(tags) if tags else list(_TT_MEME_TAGS)
    random.shuffle(pool)
    opts = {'extract_flat': True, 'quiet': True, 'no_warnings': True, 'skip_download': True, 'playlistend': 12, 'socket_timeout': 20, 'retries': 1}
    for tag in pool[:4]:
        url = 'https://www.tiktok.com/tag/' + urllib.parse.quote(tag)
        try:
            info = _tt_extract_info(url, download=False, base_opts=opts, timeout_budget=timeout_budget)
            if not info:
                continue
            entries = [e for e in info.get('entries') or [] if e and (e.get('id') or e.get('url'))]
            if entries:
                return entries
        except Exception as e:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            log_err('tiktok_meme_search', e)
            continue
    return []

def _tt_meme_download(entry):
    vid = str(entry.get('id') or entry.get('url'))
    if not vid:
        return None
    with _TT_MEME_INDEX_LOCK:
        if any((x.get('id') == vid for x in _tt_meme_load_index())):
            return None
    os.makedirs(_TT_MEME_DIR, exist_ok=True)
    stamp = hashlib.sha256(vid.encode()).hexdigest()[:16]
    outtmpl = os.path.join(_TT_MEME_DIR, f'meme_{stamp}.%(ext)s')
    opts = {'outtmpl': outtmpl, 'noplaylist': True, 'quiet': True, 'no_warnings': True, 'restrictfilenames': True, 'socket_timeout': 30, 'retries': 3, 'fragment_retries': 3, 'concurrent_fragment_downloads': 4, 'format': 'download_addr/best[height<=1080]', 'merge_output_format': 'mp4'}
    url = entry.get('webpage_url') or entry.get('url') or f'https://www.tiktok.com/@/video/{vid}'
    info = _tt_extract_info(url, download=True, base_opts=opts, timeout_budget=45)
    if not info:
        return None
    title = (info.get('title') or entry.get('title') or 'ميم تيك توك مصري').strip()
    if contains_explicit_content(title) or contains_explicit_content(str(info.get('description') or '')):
        return None
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    candidates = [outtmpl.replace('%(ext)s', 'mp4')]
    candidates += glob.glob(os.path.join(_TT_MEME_DIR, f'meme_{stamp}.*'))
    path = next((p for p in candidates if os.path.exists(p) and os.path.getsize(p) > 0), None)
    if not path:
        return None
    path = _trim_video_if_needed(path)
    item = {'id': vid, 'path': path, 'title': title[:180], 'source': url, 'created': time.time()}
    with _TT_MEME_INDEX_LOCK:
        data = _tt_meme_load_index()
        if any((x.get('id') == vid for x in data)):
            try:
                os.remove(path)
            except OSError:
                pass
            return None
        data.append(item)
        _tt_meme_save_index(data)
    _tt_meme_prune()
    return item

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _fetch_meme_clip_from_youtube(overall_deadline):
    """خطة بديلة: لو تيك توك فشل تمامًا في الدورة دي (هاشتاجات واقعة أو
    مرجعتش نتايج)، بنبحث في يوتيوب عن مقطع كوميديا/موقف مضحك مصري قصير
    ونحمّله — بنفس أسلوب _fetch_edit_clip_from_youtube بالظبط، وبنسجّله
    في نفس فهرس الميمز عشان يظهر في المخزون العادي."""
    try:
        query = random.choice(_MEME_SEARCHES)
        results = _youtube_search_multi(query, limit=12)
        if not results:
            return None
    except Exception as e:
        log_err('fetch_meme_clip_youtube_search', e)
        return None
    results = [c for c in results if not _already_sent_normalized('sent_meme_vids', c[1])]
    if not results:
        return None
    high_quality = [c for c in results if _YT_META_CACHE.get(c[1], {}).get('views', 0) >= _MEME_MIN_VIEWS]
    pool = high_quality if len(high_quality) >= 2 else results[:]
    pool = [c for c in pool if _YT_META_CACHE.get(c[1], {}).get('duration', 0) <= 300 or not _YT_META_CACHE.get(c[1], {}).get('duration')]
    pool = sorted(pool, key=lambda c: _YT_META_CACHE.get(c[1], {}).get('views', 0), reverse=True)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    top = pool[:5] or pool
    random.shuffle(top)
    candidates = top + [c for c in pool if c not in top]
    for title, vid in candidates:
        remaining = overall_deadline - time.time()
        if remaining <= 10:
            break
        if contains_explicit_content(title):
            continue
        path = None
        try:
            url = f'https://www.youtube.com/watch?v={vid}'
            meta = _YT_META_CACHE.get(vid, {'title': title, 'duration': 0})
            path, title_raw, _duration = download_media(url, media_type='mp4', deadline=min(120, remaining), known_meta=(meta.get('title') or title, meta.get('duration') or 0))
            if not path or not os.path.exists(path) or os.path.getsize(path) <= 0:
                continue
            final_title = (title_raw or title or 'ميم مصري').strip()
            if contains_explicit_content(final_title):
                try:
                    os.remove(path)
                except OSError:
                    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                    pass
                continue
            path = _trim_video_if_needed(path, max_seconds=_MEME_MAX_DURATION)
            _remember_unique('sent_meme_vids', vid, limit=10000)
            item = {'id': f'yt_{vid}', 'path': path, 'title': final_title[:180], 'source': url, 'created': time.time()}
            with _TT_MEME_INDEX_LOCK:
                data = _tt_meme_load_index()
                if any((x.get('id') == item['id'] for x in data)):
                    try:
                        os.remove(path)
                    except OSError:
                        pass
                    continue
                data.append(item)
                _tt_meme_save_index(data)
            _tt_meme_prune()
            return item
        except Exception as e:
            log_err('fetch_meme_clip_youtube_download', e)
            if path and os.path.exists(path):
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                try:
                    os.remove(path)
                except OSError:
                    pass
            continue
    return None

def _tt_meme_worker():
    while True:
        try:
            if _TT_MEME_ENABLED:
                try:
                    _fetch_meme_clip_from_youtube(time.time() + 150)
                except Exception as e:
                    log_err('fetch_meme_clip_youtube', e)
            _tt_meme_prune()
        except Exception as e:
            log_err('tiktok_meme_worker', e)
        time.sleep(_TT_MEME_INTERVAL)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def start_tiktok_meme_worker():
    global _TT_MEME_WORKER_STARTED
    with _TT_MEME_WORKER_LOCK:
        if _TT_MEME_WORKER_STARTED:
            return
        _TT_MEME_WORKER_STARTED = True
    _tt_meme_prune()
    threading.Thread(target=_tt_meme_worker, daemon=True, name='youtube-egyptian-memes').start()
    logger.info('✅ Egyptian meme worker started — source: YouTube (bounded local cache)')

def _tt_meme_pick():
    items = _tt_meme_prune()
    if not items:
        return None
    return random.choice(items)

def _send_tiktok_meme_feature(chat_id):
    item = _tt_meme_pick()
    if not item:
        try:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            item = _fetch_meme_clip_from_youtube(time.time() + 60)
        except Exception as e:
            log_err('send_tiktok_meme_feature_ondemand', e)
            item = None
    if not item:
        return False
    try:
        _send_video_with_preview(chat_id, item['path'], caption=f'😂 {esc(item.get('title', 'ميم مصري'))}', reply_markup=build_change_button('tiktok_meme'))
        return True
    except Exception as e:
        log_err('send_tiktok_meme_feature', e)
        send_rich_text(chat_id, '⚠️ تعذر إرسال الميم حاليًا\\.', parse_mode='MarkdownV2')
        return False

@bot.message_handler(func=lambda m: m.text and m.text.strip() in ('ميمز تيك', 'ميمز تيك توك', 'ميمز مصرية'))
def _tt_meme_command(msg):
    _send_tiktok_meme_feature(msg.chat.id)

@bot.message_handler(func=lambda m: True, content_types=['text'])
def general_handler(msg):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:

        def _upd(d):
            if msg.chat.type == 'private':
                if msg.from_user.id not in d['users']:
                    d['users'].append(msg.from_user.id)
            elif msg.chat.type in ('group', 'supergroup'):
                cid = str(msg.chat.id)
                link = f'https://t.me/{msg.chat.username}' if msg.chat.username else None
                info = d['groups'].get(cid)
                if not info or info.get('title') != msg.chat.title or info.get('link') != link:
                    d['groups'][cid] = {'title': msg.chat.title or 'بدون اسم', 'link': link}
        update_admin_data(_upd)
    except Exception as e:
        log_err('track_text', e)
    if not is_group(msg) or not msg.text:
        return
    text = msg.text
    if swear_filter_groups.get(msg.chat.id, False) and (not is_chat_admin(msg.chat.id, msg.from_user.id)):
        if has_swear(text):
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            idx = _swear_counter.get(msg.chat.id, 0)
            ec, ek = SWEAR_EMOJI_CYCLE[idx % len(SWEAR_EMOJI_CYCLE)]
            _swear_counter[msg.chat.id] = idx + 1
            name = esc(msg.from_user.first_name)
            try:
                bot.delete_message(msg.chat.id, msg.message_id)
            except:
                pass
            try:
                bot.restrict_chat_member(msg.chat.id, msg.from_user.id, can_send_messages=False)
                send_rich_text(msg.chat.id, f'{ce(ec, ek)} تم كتم *{name}* بسبب ألفاظ غير لائقة\\.\n{ce('triangle')} يُرجى الالتزام بأدب الحوار\\.', parse_mode='MarkdownV2')
            except:
                pass
            return
    if check_inline_reply(msg):
        return
    if check_custom_reply(msg):
        return
    if text.strip().startswith('/'):
        reply_rich_text(msg, f'{ce('warn')} الأمر ده مش موجود\\.\n{ce('bulb')} اكتب *الاوامر* عشان تشوف كل الأوامر المتاحة\\.', parse_mode='MarkdownV2')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    if auto_talk_groups.get(msg.chat.id, False):
        skip = ('يوت', 'الاوامر', 'اوامر', 'كتم', 'حظر', 'طرد', 'مسح', 'رفع', 'تنزيل', 'الساعه', 'الساعة', 'الوقت', 'التاريخ', 'معلومات', 'الجروب', 'القوانين', 'شغل', 'نكتة', 'نكته', 'اقتباس', 'حكمة', 'عملة', 'صراحه', 'صص', 'فزوره', 'ف', 'اسئله', 'كت', 'روليت', 'رو', 'عجله', 'ع', 'نرد', 'ن', 'تحدي', 'تح', 'او', 'تفعيل', 'تعطيل', 'الغاء', 'اضف', 'حذف', 'ترقيه', 'عزل', 'صلاحياتي', 'رتبتي', 'لقبي', 'ايدي')
        if any((text.strip().startswith(c) for c in skip)):
            return
        try:
            resp = requests.get(f'https://terbo-api.vercel.app/api/masry?text={urllib.parse.quote(text)}', timeout=15)
            resp.raise_for_status()
            try:
                data = resp.json()
                reply = (data.get('response') or '').strip()
            except ValueError:
                reply = remove_emojis_text(resp.text).strip()
            if not reply:
                reply = f'{ce('question')} معنديش رد على ده دلوقتي\\.'
            else:
                reply = f'{ce('robot')} {esc(reply)}'
            reply_rich_text(msg, reply, parse_mode='MarkdownV2')
        except Exception as e:
            log_err('auto_talk', e)
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
import json as _json
FEATURES_STATE_FILE = os.path.join(BASE_DIR, 'features_state.json')

def _load_features_state():
    try:
        with open(FEATURES_STATE_FILE, 'r', encoding='utf-8') as f:
            return _json.load(f)
    except Exception:
        return {'sent_quotes': [], 'sent_poems': [], 'sent_azkar': [], 'sent_memes': [], 'sent_stories': [], 'sent_threads': []}

def _save_features_state(state):
    try:
        with open(FEATURES_STATE_FILE, 'w', encoding='utf-8') as f:
            _json.dump(state, f, ensure_ascii=False)
    except Exception as e:
        log_err('save_features_state', e)
_FEAT_STATE = _load_features_state()

def _remember(key, value, limit=250):
    lst = _FEAT_STATE.setdefault(key, [])
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    lst.append(value)
    if len(lst) > limit:
        del lst[0:len(lst) - limit]
    _save_features_state(_FEAT_STATE)

def _already_sent(key, value):
    return value.strip() in [v.strip() for v in _FEAT_STATE.get(key, [])]

def _content_key(value):
    """مفتاح مقارنة يتجاهل التشكيل والمسافات الزائدة حتى لا يتكرر نفس النص
    لو جاء مرة بالتشكيل ومرة من المصدر من غير تشكيل."""
    value = unicodedata.normalize('NFKC', str(value or ''))
    value = ''.join((ch for ch in value if unicodedata.category(ch) != 'Mn'))
    return re.sub('\\s+', ' ', value).strip().casefold()

def _already_sent_normalized(key, value):
    wanted = _content_key(value)
    return bool(wanted) and any((_content_key(item) == wanted for item in _FEAT_STATE.get(key, [])))

def _remember_unique(key, value, limit=2500):
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not value or _already_sent_normalized(key, value):
        return False
    _remember(key, value, limit=limit)
    return True

def _send_feature_text(chat_id, text, reply_markup=None):
    """يبعت نص أي ميزة (اقتباس/شعر/أذكار/إلخ) بخط Bold عن طريق HTML
    parse_mode، مع تهريب أي رموز HTML خاصة جوه النص عشان الإرسال ميفشلش."""
    import html as _html_mod
    try:
        send_rich_text(chat_id, f'<b>{_html_mod.escape(text)}</b>', parse_mode='HTML', reply_markup=reply_markup)
        return True
    except Exception as e:
        log_err('send_feature_text', e)
        try:
            send_rich_text(chat_id, text, reply_markup=reply_markup)
        except Exception as e2:
            log_err('send_feature_text_fallback', e2)
        return False

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _html_blockquote(text):
    """بتلف نص في تاج <blockquote> (اقتباس تيليجرام الأصلي — نفس الشكل
    اللي بيظهر لما حد يعمل quote لرسالة على تيليجرام: خط رأسي وخلفية
    مختلفة)، بعد ما تهرّب أي رموز HTML خاصة جوّاه عشان الإرسال ميفشلش."""
    import html as _html_mod
    return f'<blockquote>{_html_mod.escape(text)}</blockquote>'

def _send_feature_html(chat_id, html_content, reply_markup=None):
    """زي _send_feature_text بالظبط، بس للمحتوى اللي جاهز فيه HTML صحيح
    فعلاً (زي اقتباس تيليجرام <blockquote> من _html_blockquote) — من غير
    أي escape تاني عشان التاجات متتحطش كنص ظاهر بدل ما تتفعّل فعليًا."""
    try:
        send_rich_text(chat_id, html_content, parse_mode='HTML', reply_markup=reply_markup)
        return True
    except Exception as e:
        log_err('send_feature_html', e)
        try:
            plain = re.sub('<[^>]+>', '', html_content)
            send_rich_text(chat_id, plain, reply_markup=reply_markup)
        except Exception as e2:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            log_err('send_feature_html_fallback', e2)
        return False

def gemini_generate(prompt, avoid_list=None, max_retries=3):
    """بيولّد نص أصلي عن طريق Gemini. بيرجع None لو المفتاح مش متظبط أو فشل."""
    if not GEMINI_API_KEY:
        return None
    url = f'https://generativelanguage.googleapis.com/v1beta/models/gemini-3.6-flash:generateContent?key={GEMINI_API_KEY}'
    full_prompt = prompt
    if avoid_list:
        sample = avoid_list[-10:]
        full_prompt += '\n\nمتكررش أي حاجة من دول:\n- ' + '\n- '.join(sample)
    for _ in range(max_retries):
        try:
            r = requests.post(url, json={'contents': [{'parts': [{'text': full_prompt}]}], 'generationConfig': {'maxOutputTokens': 500}}, timeout=20)
            r.raise_for_status()
            data = r.json()
            text = data['candidates'][0]['content']['parts'][0]['text'].strip()
            if text:
                return text
        except Exception as e:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            log_err('gemini_generate', e)
            time.sleep(1)
    return None
SAD_QUOTES_LIST = ['الوصول لم يكن صدفة.\nانتظر الإشارة.\n\nThe arrival was no accident.\nWait for the signal.', 'بعض الغياب لا يُنهي الحكاية؛ بل يتركها معلّقة في القلب.\n\nSome absences do not end the story; they leave it hanging in the heart.', 'لم يتغيّر الطريق، نحن فقط فقدنا الرغبة في الوصول.\n\nThe road did not change; we simply lost the will to arrive.', 'أحيانًا تكون آخر رسالة هي أول اعتراف بالصمت.\n\nSometimes the last message is the first confession of silence.', 'ما يؤلم ليس الرحيل، بل الأشياء التي بقيت بعده.\n\nWhat hurts is not the departure, but everything left behind.', 'كنت أبحث عن علامة، فاكتشفت أن الصمت كان الإجابة.\n\nI was looking for a sign, only to discover that silence was the answer.', 'نبدو بخير لأننا تعلّمنا كيف نُخفي ما لا يُقال.\n\nWe seem fine because we learned how to hide the unsaid.', 'ليس كل انتظار وعدًا باللقاء؛ بعضه تدريب على التخلّي.\n\nNot every wait is a promise to meet; some are lessons in letting go.', 'في داخلي مكان لا يزوره أحد، ما زال ينتظر من رحل.\n\nThere is a place inside me no one visits, still waiting for the one who left.', 'أشدّ الطرق ضجيجًا هو الطريق الذي نمشيه وحدنا.\n\nThe loudest road is the one we walk alone.']
SAD_POEMS_LIST = ['يمرُّ المساءُ على نافذتي\nولا يحملُ الصوتَ الذي أنتظرْ\nأُخبّئُ شوقي وراءَ السكوتِ\nوأدّعي أنني قد صبرتْ', 'تركتَ المكانَ كما هو\nولكنَّ قلبي تغيّرْ\nفكلُّ الزوايا تناديكَ\nوكلُّ الهدوءِ تكسّرْ', 'أمشي، ولا دربَ يعرفُني\nكأنّي غريبٌ على خطوتي\nأفتّشُ في الليلِ عنّي\nفلا أجدُ غيرَ وحدتي', 'على عتبةِ الذكرى وقفتُ\nوكان الرحيلُ قريبًا\nفما عادَ بيني وبينك\nسوى صمتِنا، مستحيلًا', 'يجيءُ الحنينُ بلا موعدٍ\nويتركُ في الروحِ نافذةْ\nأقولُ انتهى كلُّ شيءٍ\nفتكذبُني الذاكرةْ']
_REMOTE_QUOTES_URL = 'https://raw.githubusercontent.com/BoulahiaAhmed/Arabic-Quotes-Dataset/main/Arabic_Quotes.csv'
_REMOTE_POEMS_URL = 'https://raw.githubusercontent.com/sakibsh/Arabic-Poetry-Melody/main/Arabic%20Poems%20dataset.csv'
_REMOTE_AZKAR_URLS = ('https://ahegazy.github.io/muslimKit/json/azkar_sabah.json', 'https://ahegazy.github.io/muslimKit/json/azkar_massa.json', 'https://ahegazy.github.io/muslimKit/json/PostPrayer_azkar.json')
_REMOTE_QUOTES_CACHE = None
_REMOTE_POEMS_CACHE = None
_REMOTE_AZKAR_CACHE = None

def _load_remote_quotes():
    global _REMOTE_QUOTES_CACHE
    if _REMOTE_QUOTES_CACHE is not None:
        return _REMOTE_QUOTES_CACHE
    try:
        response = requests.get(_REMOTE_QUOTES_URL, timeout=20)
        response.raise_for_status()
        rows = csv.DictReader(io.StringIO(response.content.decode('utf-8-sig')))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        values = []
        for row in rows:
            quote = (row.get('quote') or '').strip()
            if quote and len(quote) <= 500 and (quote not in values):
                values.append(quote)
        random.shuffle(values)
        _REMOTE_QUOTES_CACHE = values
        logger.info('✅ تم تحميل %d اقتباس عربي من المصدر الخارجي', len(values))
    except Exception as e:
        log_err('load_remote_quotes', e)
        _REMOTE_QUOTES_CACHE = []
    return _REMOTE_QUOTES_CACHE

def _load_remote_azkar():
    global _REMOTE_AZKAR_CACHE
    if _REMOTE_AZKAR_CACHE is not None:
        return _REMOTE_AZKAR_CACHE
    values = []
    for url in _REMOTE_AZKAR_URLS:
        try:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            response = requests.get(url, timeout=15)
            response.raise_for_status()
            data = response.json()
            for item in data.get('content', []) if isinstance(data, dict) else []:
                zekr = (item.get('zekr') or '').strip()
                if zekr and (not _already_sent_normalized('sent_azkar', zekr)):
                    if not any((_content_key(x) == _content_key(zekr) for x in values)):
                        values.append(zekr)
        except Exception as e:
            log_err('load_remote_azkar', e)
    random.shuffle(values)
    _REMOTE_AZKAR_CACHE = values
    logger.info('✅ تم تحميل %d ذكر من المصادر الخارجية', len(values))
    return _REMOTE_AZKAR_CACHE

def _load_remote_poems():
    global _REMOTE_POEMS_CACHE
    if _REMOTE_POEMS_CACHE is not None:
        return _REMOTE_POEMS_CACHE
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        response = requests.get(_REMOTE_POEMS_URL, timeout=40)
        response.raise_for_status()
        rows = csv.DictReader(io.StringIO(response.content.decode('utf-8-sig')))
        values = []
        for row in rows:
            poem = (row.get('poem') or '').strip()
            emotion = (row.get('emotion') or '').strip().casefold()
            if poem and len(poem) <= 1800 and (emotion in ('sad', 'حزين', 'شجن') or not emotion):
                if not _already_sent_normalized('sent_poems', poem):
                    values.append(poem)
        random.shuffle(values)
        _REMOTE_POEMS_CACHE = values
        logger.info('✅ تم تحميل %d قصيدة عربية من المصدر الخارجي', len(values))
    except Exception as e:
        log_err('load_remote_poems', e)
        _REMOTE_POEMS_CACHE = []
    return _REMOTE_POEMS_CACHE

def _translate_quote_to_english(arabic_quote):
    """يحوّل اقتباس المصدر العربي إلى سطر إنجليزي أدبي مختصر."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return gemini_generate('Translate the following Arabic quote into natural, concise, poetic English. Return ONLY the English translation, with no quotation marks or explanation.\n' + arabic_quote, max_retries=2)

def _quote_source_already_sent(arabic_quote):
    """يفحص العربية وحدها لأن السجل يخزن الاقتباس العربي ومعه ترجمته."""
    wanted = _content_key(arabic_quote)
    for item in _FEAT_STATE.get('sent_quotes', []):
        stored_arabic = str(item).split('\n\n', 1)[0]
        if _content_key(stored_arabic) == wanted:
            return True
    return False

def feat_quote():
    remote_values = [x for x in _load_remote_quotes() if not _quote_source_already_sent(x)]
    if remote_values:
        arabic_text = random.choice(remote_values)
        english_text = _translate_quote_to_english(arabic_text)
        if english_text:
            text = f'{arabic_text}\n\n{english_text}'
        else:
            available_local = [x for x in SAD_QUOTES_LIST if not _already_sent_normalized('sent_quotes', x)]
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            text = random.choice(available_local) if available_local else arabic_text
        _remember_unique('sent_quotes', text, limit=10000)
        return {'type': 'text', 'content': f'{_html_blockquote(text)}', 'html': True}
    text = gemini_generate('Write one original, short, sad and mysterious quote in EXACTLY this format:\nArabic line(s)\n\nEnglish translation line(s)\nUse the mood of: الوصول لم يكن صدفة. / انتظر الإشارة.\nWrite about loss, waiting, silence, or departure. No author name, quotes, or explanation.', avoid_list=_FEAT_STATE.get('sent_quotes'))
    if not text:
        available = [x for x in SAD_QUOTES_LIST if not _already_sent('sent_quotes', x)]
        if not available:
            return {'type': 'text', 'content': '⚠️ خلصت الاقتباسات الجديدة مؤقتًا، حدّث المصدر أو جرّب لاحقًا.'}
        text = random.choice(available or SAD_QUOTES_LIST)
    _remember_unique('sent_quotes', text, limit=10000)
    return {'type': 'text', 'content': f'{_html_blockquote(text)}', 'html': True}

def feat_saraha():
    """سؤال صراحة من Gemini مع fallback محلي وسجل يمنع إعادة السؤال."""
    text = gemini_generate('اكتب سؤال صراحة واحد فقط باللهجة المصرية العامية، قصير وشيق، عن الإحساس أو المشاعر أو الذكريات أو العلاقات، مثل: بتثق في إحساسك؟ اكتب السؤال فقط بدون مقدمة أو ترقيم أو علامات تنصيص.', avoid_list=_FEAT_STATE.get('sent_saraha'), max_retries=2)
    if not text or _already_sent_normalized('sent_saraha', text):
        available = [x for x in SARAHA_QS_FALLBACK if not _already_sent_normalized('sent_saraha', x)]
        if not available:
            return {'type': 'text', 'content': '⚠️ خلصت أسئلة الصراحة الجديدة حاليًا، جرّب لاحقًا.'}
        text = random.choice(available)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    _remember_unique('sent_saraha', text, limit=10000)
    return {'type': 'text', 'content': f'صراحة:\n\n{text}'}

def feat_poem():
    remote_values = [x for x in _load_remote_poems() if not _already_sent_normalized('sent_poems', x)]
    if remote_values:
        text = random.choice(remote_values)
        _remember_unique('sent_poems', text, limit=10000)
        return {'type': 'text', 'content': f'{_html_blockquote(text)}', 'html': True}
    text = gemini_generate('اكتب مقطع شعر عربي فصيح أصلي حزين ومؤثر (4 أسطر بحد أقصى) من تأليفك أنت، عن الفقد أو الغياب أو الانتظار أو الوحدة، بصور بسيطة ومن غير اسم شاعر معروف أو شرح خارج الأبيات.', avoid_list=_FEAT_STATE.get('sent_poems'))
    if not text:
        available = [x for x in SAD_POEMS_LIST if not _already_sent('sent_poems', x)]
        if not available:
            return {'type': 'text', 'content': '⚠️ خلصت القصائد الجديدة حاليًا، جرّب لاحقًا بعد تحديث المصدر.'}
        text = random.choice(available)
    elif _already_sent_normalized('sent_poems', text):
        return {'type': 'text', 'content': '⚠️ تم العثور على قصيدة مكررة، اضغط تغيير للحصول على قصيدة أخرى.'}
    _remember_unique('sent_poems', text, limit=10000)
    return {'type': 'text', 'content': f'{_html_blockquote(text)}', 'html': True}
STORIES_DIR = os.path.join(BASE_DIR, 'downloads')
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
_ARABIC_FONT_PATH = os.path.join(BASE_DIR, 'fonts', 'Amiri-Regular.ttf')
_ARABIC_FONT_URL = 'https://raw.githubusercontent.com/alif-type/amiri/master/Amiri-Regular.ttf'
_ARABIC_FONT_READY = False

def _ensure_arabic_font():
    """بيحمّل خط عربي (Amiri) مرة واحدة بس ويسجّله في reportlab عشان
    النص العربي يظهر صح جوه الـ PDF بدل مربعات سودة."""
    global _ARABIC_FONT_READY
    if _ARABIC_FONT_READY and os.path.exists(_ARABIC_FONT_PATH):
        return True
    try:
        os.makedirs(os.path.dirname(_ARABIC_FONT_PATH), exist_ok=True)
        if not os.path.exists(_ARABIC_FONT_PATH):
            r = requests.get(_ARABIC_FONT_URL, timeout=30)
            r.raise_for_status()
            with open(_ARABIC_FONT_PATH, 'wb') as fh:
                fh.write(r.content)
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.ttfonts import TTFont
        if 'Amiri' not in pdfmetrics.getRegisteredFontNames():
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            pdfmetrics.registerFont(TTFont('Amiri', _ARABIC_FONT_PATH))
        _ARABIC_FONT_READY = True
        return True
    except Exception as e:
        log_err('ensure_arabic_font', e)
        return False

def _shape_arabic(text):
    """بيربط حروف الكلمة العربية ببعض ويرتبها من اليمين لليسار عشان
    reportlab (اللي أصلًا مصمم لنصوص LTR) يعرضها صح."""
    try:
        import arabic_reshaper
        from bidi.algorithm import get_display
        return get_display(arabic_reshaper.reshape(text))
    except Exception as e:
        log_err('shape_arabic', e)
        return text

def _build_story_pdf(title, body):
    """يبني ملف PDF لقصة عربية (عنوان + فقرات) ويرجّع مساره على الهارد،
    أو None لو حصل خطأ غير متوقع."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        from xml.sax.saxutils import escape
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.units import cm
        from reportlab.lib.enums import TA_RIGHT
        from reportlab.lib.styles import ParagraphStyle
        from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
        os.makedirs(STORIES_DIR, exist_ok=True)
        font_ok = _ensure_arabic_font()
        font_name = 'Amiri' if font_ok else 'Helvetica'
        path = os.path.join(STORIES_DIR, f'story_{hashlib.md5(body.encode('utf-8')).hexdigest()}.pdf')
        doc = SimpleDocTemplate(path, pagesize=A4, rightMargin=2.2 * cm, leftMargin=2.2 * cm, topMargin=2.2 * cm, bottomMargin=2.2 * cm)
        title_style = ParagraphStyle('ArabicTitle', fontName=font_name, fontSize=19, leading=28, alignment=TA_RIGHT, spaceAfter=18)
        body_style = ParagraphStyle('ArabicBody', fontName=font_name, fontSize=13.5, leading=23, alignment=TA_RIGHT)

        def _prep(t):
            t = escape(t.strip())
            return _shape_arabic(t) if font_ok else t
        flow = [Paragraph(_prep(title), title_style), Spacer(1, 10)]
        for para in body.split('\n'):
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            para = para.strip()
            if not para:
                continue
            flow.append(Paragraph(_prep(para), body_style))
            flow.append(Spacer(1, 10))
        doc.build(flow)
        return path
    except Exception as e:
        log_err('build_story_pdf', e)
        return None
_HINDAWI_LISTING_PAGES = 215
_HINDAWI_BOOK_RE = re.compile('class="book"[^>]*>.*?class="details".*?<h2[^>]*>\\s*<a[^>]+href="([^"]+)"[^>]*>(.*?)</a>', re.S)

def _fetch_random_hindawi_pdf():
    """يفتح صفحة عشوائية من فهرس مؤسسة هنداوي، يلقط كتاب/قصة لسه ما
    اتبعتش، يحمّل ملف الـ PDF بتاعه فعليًا، ويرجّع (مسار_الملف, العنوان)
    أو None لو فشل (الشبكة، أو كل الكتب في الصفحة اتبعتوا قبل كده)."""
    try:
        page_num = random.randint(1, _HINDAWI_LISTING_PAGES)
        r = requests.get(f'https://www.hindawi.org/books/{page_num}/', timeout=20)
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        r.raise_for_status()
        try:
            from bs4 import BeautifulSoup
            soup = BeautifulSoup(r.text, 'html.parser')
            entries = []
            for book in soup.find_all(class_='book'):
                try:
                    details = book.find(class_='details')
                    href = details.h2.a['href']
                    title = details.h2.a.get_text().strip()
                    book_id = href.strip('/').split('/')[-1]
                    entries.append((book_id, title))
                except Exception:
                    continue
        except Exception:
            entries = [(href.strip('/').split('/')[-1], re.sub('<.*?>', '', title).strip()) for href, title in _HINDAWI_BOOK_RE.findall(r.text)]
        random.shuffle(entries)
        for book_id, title in entries:
            if not book_id or not title or _already_sent('sent_hindawi_ids', book_id):
                continue
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            pdf_url = f'https://www.hindawi.org/books/{book_id}.pdf'
            try:
                pr = requests.get(pdf_url, timeout=40)
                pr.raise_for_status()
                if not pr.content.startswith(b'%PDF'):
                    continue
            except Exception:
                continue
            os.makedirs(STORIES_DIR, exist_ok=True)
            path = os.path.join(STORIES_DIR, f'hindawi_{book_id}.pdf')
            with open(path, 'wb') as fh:
                fh.write(pr.content)
            _remember('sent_hindawi_ids', book_id, limit=500)
            return (path, title)
        return None
    except Exception as e:
        log_err('fetch_random_hindawi_pdf', e)
        return None

def feat_story():
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    result = _fetch_random_hindawi_pdf()
    if not result:
        return {'type': 'text', 'content': '⚠️ تعذّر جلب قصة من مؤسسة هنداوي حاليًا، جرب تاني بعد شوية.'}
    path, title = result
    return {'type': 'document', 'content': path, 'caption': f'📖 {title}\n(مؤسسة هنداوي - مجاني وقانوني بالكامل)'}

def feat_thread():
    text = gemini_generate('اكتب ثريد قصير أصلي بالعربي (5 نقاط مرقّمة بحد أقصى) بأسلوب ثريدات تويتر، عن موضوع مفيد أو ملهم مختلف كل مرة (تطوير ذات، نصايح حياة، حقائق ممتعة).', avoid_list=_FEAT_STATE.get('sent_threads'))
    if not text:
        return {'type': 'text', 'content': '⚠️ ميزة الثريد محتاجة GEMINI_API_KEY متظبط على السيرفر.'}
    _remember('sent_threads', text)
    return {'type': 'text', 'content': f'{text}'}
AZKAR_LIST = ['سُبْحَانَ اللَّهِ وَبِحَمْدِهِ، سُبْحَانَ اللَّهِ الْعَظِيمِ', 'لَا إِلَهَ إِلَّا اللَّهُ وَحْدَهُ لَا شَرِيكَ لَهُ', 'أَسْتَغْفِرُ اللَّهَ وَأَتُوبُ إِلَيْهِ', 'الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ', 'اللَّهُمَّ صَلِّ وَسَلِّمْ عَلَى نَبِيِّنَا مُحَمَّد', 'حَسْبُنَا اللَّهُ وَنِعْمَ الْوَكِيلُ', 'لَا حَوْلَ وَلَا قُوَّةَ إِلَّا بِاللَّهِ', 'اللَّهُمَّ أَعِنِّي عَلَى ذِكْرِكَ وَشُكْرِكَ وَحُسْنِ عِبَادَتِكَ', 'رَبِّ اشْرَحْ لِي صَدْرِي وَيَسِّرْ لِي أَمْرِي', 'اللَّهُمَّ إِنِّي أَسْأَلُكَ الْعَافِيَةَ فِي الدُّنْيَا وَالْآخِرَةِ', 'رَضِيتُ بِاللَّهِ رَبًّا وَبِالْإِسْلَامِ دِينًا وَبِمُحَمَّدٍ ﷺ نَبِيًّا', 'اللَّهُمَّ بَارِكْ لَنَا فِيمَا رَزَقْتَنَا', 'سُبْحَانَ اللَّهِ وَالْحَمْدُ لِلَّهِ وَلَا إِلَهَ إِلَّا اللَّهُ وَاللَّهُ أَكْبَرُ', 'اللَّهُمَّ اهْدِنِي وَسَدِّدْنِي', 'يَا حَيُّ يَا قَيُّومُ بِرَحْمَتِكَ أَسْتَغِيثُ']

def feat_azkar():
    remote_values = [x for x in _load_remote_azkar() if not _already_sent_normalized('sent_azkar', x)]
    if remote_values:
        text = random.choice(remote_values)
        _remember_unique('sent_azkar', text, limit=10000)
        return {'type': 'text', 'content': f'{_html_blockquote(text)}', 'html': True}
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    local_values = [x for x in AZKAR_LIST if not _already_sent_normalized('sent_azkar', x)]
    if local_values:
        text = random.choice(local_values)
        _remember_unique('sent_azkar', text, limit=10000)
        return {'type': 'text', 'content': f'{_html_blockquote(text)}', 'html': True}
    return {'type': 'text', 'content': '⚠️ خلصت الأذكار الموجودة بدون تكرار حاليًا، حدّث المصدر أو امسح سجل الأذكار.'}
_QURAN_CACHE = {'reciters': None, 'suwar': None}

def _load_quran_cache():
    if _QURAN_CACHE['reciters'] is None:
        try:
            r = requests.get('https://mp3quran.net/api/v3/reciters?language=ar', timeout=15)
            r.raise_for_status()
            _QURAN_CACHE['reciters'] = r.json().get('reciters', [])
        except Exception as e:
            log_err('quran_reciters', e)
            _QURAN_CACHE['reciters'] = []
    if _QURAN_CACHE['suwar'] is None:
        try:
            r = requests.get('https://mp3quran.net/api/v3/suwar?language=ar', timeout=15)
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            r.raise_for_status()
            _QURAN_CACHE['suwar'] = {s['id']: s['name'] for s in r.json().get('suwar', [])}
        except Exception as e:
            log_err('quran_suwar', e)
            _QURAN_CACHE['suwar'] = {}

def feat_quran():
    _load_quran_cache()
    reciters = _QURAN_CACHE['reciters']
    if not reciters:
        return {'type': 'text', 'content': '⚠️ تعذّر الوصول لخدمة mp3quran.net دلوقتي، جرب تاني.'}
    reciter = random.choice(reciters)
    moshaf_list = reciter.get('moshaf', [])
    if not moshaf_list:
        return feat_quran()
    moshaf = random.choice(moshaf_list)
    surah_ids = [int(x) for x in moshaf.get('surah_list', '').split(',') if x.strip().isdigit()]
    if not surah_ids:
        return feat_quran()
    surah_id = random.choice(surah_ids)
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    server = moshaf.get('server', '')
    if not server.endswith('/'):
        server += '/'
    url = f'{server}{surah_id:03d}.mp3'
    surah_name = _QURAN_CACHE['suwar'].get(surah_id, f'رقم {surah_id}')
    caption = f'📖 سورة {surah_name} — بصوت الشيخ {reciter.get('name', '')}'
    return {'type': 'audio', 'content': url, 'caption': caption}

def feat_book():
    result = _fetch_random_hindawi_pdf()
    if not result:
        return {'type': 'text', 'content': '⚠️ تعذّر جلب كتاب من مؤسسة هنداوي حاليًا، جرب تاني بعد شوية.'}
    path, title = result
    return {'type': 'document', 'content': path, 'caption': f'📚 {title}\n(مؤسسة هنداوي - مجاني وقانوني بالكامل)'}
_WALLPAPER_TOPICS = ['nature', 'sunset', 'mountains', 'ocean', 'space', 'flowers', 'city night', 'abstract art', 'forest', 'sky clouds']

# Pixabay results are cached in memory only (no media files are saved on disk).
_PIXABAY_VIDEO_CACHE = {'expires': 0, 'items': []}

def feat_video():
    if not PIXABAY_API_KEY:
        return {'type': 'text', 'content': '⚠️ ميزة الفيديوهات تحتاج PIXABAY_API_KEY مضبوط على السيرفر.'}
    try:
        now = time.time()
        cached = _PIXABAY_VIDEO_CACHE
        if cached['expires'] > now and cached['items']:
            hit = random.choice(cached['items'])
        else:
            topic = random.choice(_WALLPAPER_TOPICS)
            r = requests.get(
                'https://pixabay.com/api/videos/',
                params={'key': PIXABAY_API_KEY, 'q': topic, 'per_page': 20, 'safesearch': 'true'},
                timeout=15,
            )
            r.raise_for_status()
            hits = r.json().get('hits', [])
            items = []
            for item in hits:
                variants = item.get('videos') or {}
                video = variants.get('medium') or variants.get('small') or variants.get('large')
                if video and video.get('url'):
                    items.append(video['url'])
            if not items:
                return {'type': 'text', 'content': '⚠️ ما حصلت فيديوهات بهالموضوع حالياً، جرّب مرة ثانية.'}
            cached['items'] = items
            cached['expires'] = now + 24 * 60 * 60
            hit = random.choice(items)
        return {'type': 'video', 'content': hit, 'caption': '🎬 فيديو (مصدر: Pixabay - مجاني)'}
    except Exception as e:
        log_err('feat_video_pixabay', e)
        return {'type': 'text', 'content': '⚠️ حصل خطأ في جلب الفيديو، جرّب مرة ثانية.'}
_EDIT_FEED_RUNNING = set()
_EDIT_SUBSCRIBERS_FILE = os.path.join(BASE_DIR, 'edit_feed_subscribers.json')

def _load_edit_subscribers():
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        with open(_EDIT_SUBSCRIBERS_FILE, 'r', encoding='utf-8') as fh:
            data = json.load(fh)
        return {int(x) for x in data if str(x).lstrip('-').isdigit()}
    except Exception:
        return set()

def _save_edit_subscribers(items):
    try:
        with open(_EDIT_SUBSCRIBERS_FILE, 'w', encoding='utf-8') as fh:
            json.dump(sorted(items), fh)
    except Exception as e:
        log_err('save_edit_subscribers', e)
_EDIT_SUBSCRIBERS = _load_edit_subscribers()
_EDIT_SEARCHES = ('professional cinematic edit montage 4K', 'top tier anime edit montage aesthetic', 'best football edit montage cinematic', 'car edit montage cinematic 4K aesthetic', 'movie edit montage aesthetic cinematic', 'capcut edit montage no talking aesthetic', 'sigma edit montage cinematic aesthetic', 'gym edit montage cinematic aesthetic', 'new viral cinematic edit short 2026', 'sad aesthetic edit short cinematic', 'arabic edit montage cinematic')
_EDIT_MIN_VIEWS = 300000
_EDIT_TUTORIAL_KEYWORDS = ('tutorial', 'how to', 'how i edit', 'how to edit', 'learn', 'course', 'tips and tricks', 'step by step', 'beginner', 'guide', 'explained', 'شرح', 'تعليم', 'تعلم', 'كورس', 'دورة', 'طريقة عمل', 'طريقة عمل مونتاج', 'ازاي تعمل', 'إزاي تعمل', 'احترف', 'دروس')

def _is_tutorial_title(title):
    if not title:
        return False
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    t = title.lower()
    return any((kw in t for kw in _EDIT_TUTORIAL_KEYWORDS))
_EDIT_BUFFER_SIZE = 10
_EDIT_FEED_INTERVAL = 600
_EDIT_CLIP_BUFFER = queue.Queue()
_EDIT_BUFFER_FILLER_STARTED = False
_EDIT_BUFFER_LOCK = threading.Lock()

def _fetch_edit_clip_from_tiktok(overall_deadline):
    """خطة أولى: يبحث في صفحات هاشتاج تيك توك ويجلب فيديو إيدت قصير من
    هناك ويحفظه مؤقتًا للمخزن. صفحات الهاشتاج دي بتتغير/بتتحظر من تيك توك
    بشكل متكرر، فالدالة دي ممكن ترجع None كتير — عادي، الخطة البديلة
    (_fetch_edit_clip_from_youtube) هي اللي بتمسك الموقف وقتها."""
    edit_dir = os.path.join(BASE_DIR, 'tiktok_edits')
    edit_index = os.path.join(BASE_DIR, 'tiktok_edits_index.json')
    edit_tags = ('edit_video', 'edits', 'فيديوهات_ايدت', 'ايدت_فيديو', 'football_edit', 'anime_edit', 'car_edit', 'cinematic_edit', 'sad_edit', 'love_edit', 'capcut_edit')
    os.makedirs(edit_dir, exist_ok=True)

    def load_ids():
        try:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            with open(edit_index, 'r', encoding='utf-8') as fh:
                return json.load(fh)
        except Exception:
            return []

    def save_ids(items):
        tmp = edit_index + '.tmp'
        with open(tmp, 'w', encoding='utf-8') as fh:
            json.dump(items[-500:], fh, ensure_ascii=False, indent=2)
        os.replace(tmp, edit_index)
    try:
        import yt_dlp
    except ImportError:
        _ensure_pkg('yt-dlp', 'yt_dlp')
        import yt_dlp
    tags_to_try = list(edit_tags)
    random.shuffle(tags_to_try)
    entries = []
    search_opts = {'extract_flat': True, 'quiet': True, 'no_warnings': True, 'skip_download': True, 'playlistend': 15, 'socket_timeout': 40, 'retries': 2}
    for tag in tags_to_try[:4]:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if time.time() >= overall_deadline:
            break
        try:
            tag_url = 'https://www.tiktok.com/tag/' + urllib.parse.quote(tag)
            listing = _tt_extract_info(tag_url, download=False, base_opts=search_opts, timeout_budget=25)
            if not listing:
                continue
            found = [
                e for e in listing.get('entries') or []
                if isinstance(e, dict) and str(e.get('id') or '').isdigit()
            ]
            if found:
                entries = found
                break
        except Exception as e:
            log_err('fetch_edit_tiktok_search', e)
            continue
    if not entries:
        return None
    random.shuffle(entries)
    old_ids = {str(x.get('id')) for x in load_ids() if isinstance(x, dict)}
    for entry in entries:
        if time.time() >= overall_deadline:
            break
        vid = str(entry.get('id') or '')
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        if not vid or vid in old_ids:
            continue
        path = None
        try:
            stamp = hashlib.sha256(vid.encode()).hexdigest()[:16]
            outtmpl = os.path.join(edit_dir, f'edit_{stamp}.%(ext)s')
            opts = {'outtmpl': outtmpl, 'noplaylist': True, 'quiet': True, 'no_warnings': True, 'restrictfilenames': True, 'socket_timeout': 30, 'retries': 3, 'fragment_retries': 3, 'concurrent_fragment_downloads': 4, 'format': 'download_addr/best[height<=1080]', 'merge_output_format': 'mp4'}
            candidate_url = entry.get('webpage_url') or entry.get('url') or ''
            if isinstance(candidate_url, str) and candidate_url.startswith(('https://', 'http://')):
                url = candidate_url
            else:
                url = f'https://www.tiktok.com/@/video/{vid}'
            remaining = max(10, overall_deadline - time.time())
            info = _tt_extract_info(url, download=True, base_opts=opts, timeout_budget=min(45, remaining))
            if not info:
                continue
            title = (info.get('title') or entry.get('title') or 'TikTok Edit').strip()
            description = str(info.get('description') or '')
            if contains_explicit_content(title) or contains_explicit_content(description):
                continue
            candidates = [outtmpl.replace('%(ext)s', 'mp4')]
            candidates += glob.glob(os.path.join(edit_dir, f'edit_{stamp}.*'))
            path = next((x for x in candidates if os.path.exists(x) and os.path.getsize(x) > 0), None)
            if not path:
                continue
            path = _trim_video_if_needed(path)
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            records = load_ids()
            records.append({'id': vid, 'path': path, 'title': title[:160], 'created': time.time()})
            save_ids(records)
            return (path, title[:160])
        except Exception as e:
            log_err('fetch_edit_tiktok_download', e)
            if path and os.path.exists(path):
                try:
                    os.remove(path)
                except OSError:
                    pass
    return None

def _fetch_edit_clip_from_youtube(overall_deadline):
    """خطة بديلة: لو تيك توك فشل (صفحة الهاشتاج اتحظرت/اتغيرت)، بنبحث في
    يوتيوب عن مقطع مونتاج/إيدت سينمائي ونحمّله — بنفس أسلوب ميزة "اطربني"
    (_fetch_entertain_clip_to_disk) بالظبط: بحث بـ _EDIT_SEARCHES، استبعاد
    فيديوهات الشرح/التعليم، تفضيل الأعلى مشاهدة، وتحميل عبر download_media
    (yt-dlp + Prexzy API كخطة بديلة داخلها هي كمان)."""
    try:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        query = random.choice(_EDIT_SEARCHES)
        results = _youtube_search_multi(query, limit=12)
        if not results:
            return None
    except Exception as e:
        log_err('fetch_edit_clip_youtube_search', e)
        return None
    results = [c for c in results if not _is_tutorial_title(c[0]) and (not _already_sent_normalized('sent_edit_vids', c[1]))]
    if not results:
        return None
    high_quality = [c for c in results if _YT_META_CACHE.get(c[1], {}).get('views', 0) >= _EDIT_MIN_VIEWS]
    pool = high_quality if len(high_quality) >= 2 else results[:]
    pool = [c for c in pool if _YT_META_CACHE.get(c[1], {}).get('duration', 0) <= 600 or not _YT_META_CACHE.get(c[1], {}).get('duration')]
    pool = sorted(pool, key=lambda c: _YT_META_CACHE.get(c[1], {}).get('views', 0), reverse=True)
    top = pool[:5] or pool
    random.shuffle(top)
    candidates = top + [c for c in pool if c not in top]
    for title, vid in candidates:
        remaining = overall_deadline - time.time()
        if remaining <= 10:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            break
        if contains_explicit_content(title):
            continue
        path = None
        try:
            url = f'https://www.youtube.com/watch?v={vid}'
            meta = _YT_META_CACHE.get(vid, {'title': title, 'duration': 0})
            path, title_raw, _duration = download_media(url, media_type='mp4', deadline=min(150, remaining), known_meta=(meta.get('title') or title, meta.get('duration') or 0))
            if not path or not os.path.exists(path) or os.path.getsize(path) <= 0:
                continue
            final_title = (title_raw or title or 'TikTok Edit').strip()
            if contains_explicit_content(final_title):
                try:
                    os.remove(path)
                except OSError:
                    pass
                continue
            path = _trim_video_if_needed(path)
            _remember_unique('sent_edit_vids', vid, limit=10000)
            return (path, final_title[:160])
        except Exception as e:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            log_err('fetch_edit_clip_youtube_download', e)
            if path and os.path.exists(path):
                try:
                    os.remove(path)
                except OSError:
                    pass
            continue
    return None

def _fetch_edit_clip_to_disk(overall_deadline):
    """يجلب فيديو إيدت قصير جاهز للمخزن: تيك توك هو المصدر الأساسي (بحث
    بالهاشتاج)، ولو فشل تمامًا (مفيش نتايج/التحميل اترفض) بيدوّر تلقائيًا
    على مقطع مونتاج من يوتيوب بدل ما نوصل لرسالة فشل للمستخدم."""
    # TikTok hashtag pages currently return malformed/unstable JSON on some
    # server networks; use the YouTube source for the background edit buffer.
    remaining = overall_deadline - time.time()
    if remaining <= 10:
        return None
    return _fetch_edit_clip_from_youtube(overall_deadline)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _edit_buffer_filler():
    """ثريد خلفية دايم الشغل — بيحافظ على مخزون _EDIT_BUFFER_SIZE مقطع جاهز
    على طول. بيشتغل من لحظة تشغيل البوت (مش بس لما حد يشترك)."""
    while True:
        try:
            if _EDIT_CLIP_BUFFER.qsize() < _EDIT_BUFFER_SIZE:
                result = _fetch_edit_clip_to_disk(time.time() + 180)
                if result:
                    _EDIT_CLIP_BUFFER.put(result)
                else:
                    time.sleep(10)
            else:
                time.sleep(5)
        except Exception as e:
            log_err('edit_buffer_filler', e)
            time.sleep(10)

def start_edit_buffer_filler():
    """بيشغّل ثريد تجهيز المخزون مرة واحدة بس، بغض النظر عن عدد المشتركين."""
    global _EDIT_BUFFER_FILLER_STARTED
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    with _EDIT_BUFFER_LOCK:
        if _EDIT_BUFFER_FILLER_STARTED:
            return
        _EDIT_BUFFER_FILLER_STARTED = True
    threading.Thread(target=_edit_buffer_filler, daemon=True, name='edit-buffer-filler').start()

def _send_edit_clip(chat_id):
    """بياخد مقطع جاهز من المخزون (_EDIT_CLIP_BUFFER) ويبعته فورًا من غير
    استنى تحميل. لو المخزون فاضي استثنائيًا (أول تشغيل قبل ما يتجهز، أو ضغط
    كبير من مشتركين كتير مرة واحدة)، بيستنى شوية ثم يرجع لتحميل مباشر
    كخطة بديلة عشان الموجز ميقفش."""
    start_edit_buffer_filler()
    clip_path, title = (None, None)
    try:
        clip_path, title = _EDIT_CLIP_BUFFER.get(timeout=45)
    except queue.Empty:
        pass
    if not clip_path:
        result = _fetch_edit_clip_to_disk(time.time() + 180)
        if result:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            clip_path, title = result
    if not clip_path:
        _send_edit_fallback(chat_id)
        return False
    try:
        _send_video_with_preview(chat_id, clip_path, caption='🔄 اضغط الزر لتغيير', reply_markup=build_change_button('edit'))
        return True
    except Exception as e:
        log_err('send_edit_clip', e)
        _send_edit_fallback(chat_id)
        return False
    finally:
        if clip_path and os.path.exists(clip_path):
            try:
                os.remove(clip_path)
            except OSError:
                pass

def _send_edit_fallback(chat_id):
    """يوتيوب قد يرفض التحميل من بعض السيرفرات؛ نرسل فيديو ستوك قصير
    كبديل فوري بدل ترك موجز ايدت بلا محتوى."""
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    try:
        fallback = feat_video()
        if fallback.get('type') == 'video':
            send_rich_media_video(chat_id, fallback['content'], caption='🔄 اضغط الزر لتغيير', reply_markup=build_change_button('edit'))
        else:
            send_rich_text(chat_id, '⚠️ تعذر تحميل ايدت حاليًا، هنجرب تلقائيًا بعد 5 دقائق.')
    except Exception as fallback_error:
        log_err('send_edit_clip_fallback', fallback_error)

def _edit_feed_worker(chat_id):
    try:
        while True:
            try:
                _send_edit_clip(chat_id)
            except Exception as e:
                log_err('edit_feed_worker_cycle', e)
            time.sleep(_EDIT_FEED_INTERVAL)
    finally:
        _EDIT_FEED_RUNNING.discard(chat_id)

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def start_edit_feed(chat_id):
    _EDIT_SUBSCRIBERS.add(int(chat_id))
    _save_edit_subscribers(_EDIT_SUBSCRIBERS)
    if chat_id in _EDIT_FEED_RUNNING:
        return
    _EDIT_FEED_RUNNING.add(chat_id)
    threading.Thread(target=_edit_feed_worker, args=(chat_id,), daemon=True, name=f'edit-feed-{chat_id}').start()

def resume_edit_feeds_on_startup():
    """يشغل أول تحميل فورًا لكل شات اشترك سابقًا في موجز ايدت."""
    for chat_id in list(_EDIT_SUBSCRIBERS):
        if chat_id in _EDIT_FEED_RUNNING:
            continue
        _EDIT_FEED_RUNNING.add(chat_id)
        threading.Thread(target=_edit_feed_worker, args=(chat_id,), daemon=True, name=f'edit-feed-start-{chat_id}').start()
_STORY_FEED_RUNNING = set()
_STORY_SUBSCRIBERS_FILE = os.path.join(BASE_DIR, 'story_feed_subscribers.json')
_STORY_FEED_INTERVAL = 300
_STORY_BUFFER_SIZE = 5
_STORY_PDF_BUFFER = queue.Queue()
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
_STORY_BUFFER_FILLER_STARTED = False
_STORY_BUFFER_LOCK = threading.Lock()

def _load_story_subscribers():
    try:
        with open(_STORY_SUBSCRIBERS_FILE, 'r', encoding='utf-8') as fh:
            data = json.load(fh)
        return {int(x) for x in data if str(x).lstrip('-').isdigit()}
    except Exception:
        return set()

def _save_story_subscribers(items):
    try:
        with open(_STORY_SUBSCRIBERS_FILE, 'w', encoding='utf-8') as fh:
            json.dump(sorted(items), fh)
    except Exception as e:
        log_err('save_story_subscribers', e)
_STORY_SUBSCRIBERS = _load_story_subscribers()

def _story_buffer_filler():
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    """ثريد خلفية دايم الشغل — بيحافظ على مخزون _STORY_BUFFER_SIZE قصة
    PDF جاهزة على طول، بنفس أسلوب مخزون الإيدت والصوتيات الحزينة."""
    while True:
        try:
            if _STORY_PDF_BUFFER.qsize() < _STORY_BUFFER_SIZE:
                result = feat_story()
                if result.get('type') == 'document':
                    _STORY_PDF_BUFFER.put((result['content'], result.get('caption', '📖 قصة جديدة')))
                else:
                    time.sleep(10)
            else:
                time.sleep(5)
        except Exception as e:
            log_err('story_buffer_filler', e)
            time.sleep(10)

def start_story_buffer_filler():
    """بيشغّل ثريد تجهيز مخزون القصص مرة واحدة بس من أول لحظة تشغيل
    البوت، بغض النظر عن وجود مشتركين."""
    global _STORY_BUFFER_FILLER_STARTED
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    with _STORY_BUFFER_LOCK:
        if _STORY_BUFFER_FILLER_STARTED:
            return
        _STORY_BUFFER_FILLER_STARTED = True
    threading.Thread(target=_story_buffer_filler, daemon=True, name='story-buffer-filler').start()

def _send_story_pdf(chat_id):
    """بياخد قصة PDF جاهزة من المخزون ويبعتها فورًا، ولو المخزون فاضي
    استثنائيًا بيولّد واحدة مباشرة كخطة بديلة."""
    start_story_buffer_filler()
    path, caption = (None, None)
    try:
        path, caption = _STORY_PDF_BUFFER.get(timeout=45)
    except queue.Empty:
        pass
    if not path:
        result = feat_story()
        if result.get('type') == 'document':
            path, caption = (result['content'], result.get('caption', '📖 قصة جديدة'))
        else:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            send_rich_text(chat_id, result.get('content', '⚠️ تعذّر توليد قصة حاليًا، هنجرب تلقائيًا بعد شوية.'))
            return False
    try:
        with open(path, 'rb') as fh:
            send_rich_media_document(chat_id, fh, caption=(caption or '📖 قصة جديدة') + '\n\n🔄 اضغط الزر لتغيير', reply_markup=build_change_button('story'))
        return True
    except Exception as e:
        log_err('send_story_pdf', e)
        return False
    finally:
        if path and os.path.exists(path):
            try:
                os.remove(path)
            except OSError:
                pass

def _story_feed_worker(chat_id):
    try:
        while True:
            _send_story_pdf(chat_id)
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            time.sleep(_STORY_FEED_INTERVAL)
    finally:
        _STORY_FEED_RUNNING.discard(chat_id)

def start_story_feed(chat_id):
    _STORY_SUBSCRIBERS.add(int(chat_id))
    _save_story_subscribers(_STORY_SUBSCRIBERS)
    if chat_id in _STORY_FEED_RUNNING:
        return
    _STORY_FEED_RUNNING.add(chat_id)
    threading.Thread(target=_story_feed_worker, args=(chat_id,), daemon=True, name=f'story-feed-{chat_id}').start()

def resume_story_feeds_on_startup():
    """يشغل أول قصة فورًا لكل شات اشترك سابقًا في موجز القصص."""
    for chat_id in list(_STORY_SUBSCRIBERS):
        if chat_id in _STORY_FEED_RUNNING:
            continue
        _STORY_FEED_RUNNING.add(chat_id)
        threading.Thread(target=_story_feed_worker, args=(chat_id,), daemon=True, name=f'story-feed-start-{chat_id}').start()
_ENTERTAIN_FEED_RUNNING = set()
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
_ENTERTAIN_SUBSCRIBERS_FILE = os.path.join(BASE_DIR, 'entertain_feed_subscribers.json')
_ENTERTAIN_FEED_INTERVAL = 600
_ENTERTAIN_SEARCHES = ('اغاني مصرية مؤثرة حزينة شورت', 'اغاني مصرية مشهورة عن الفراق والذكريات', 'اغاني مصرية رومانسية مؤثرة shorts', 'شايف نفسك وصلت لايه اغنية', 'اغاني مصرية حزينة حالات واتس', 'اغاني مصرية ترند مؤثرة 2026', 'اغاني عمرو دياب تامر عاشور شيرين حزين', 'اغاني مصرية حزينة edit sound', 'sad Egyptian songs emotional shorts', 'heartbreak Egyptian music edit', 'sad piano music shorts', 'sad edit sound shorts')
_ENTERTAIN_MIN_VIEWS = 50000
_ENTERTAIN_BUFFER_SIZE = 10
_ENTERTAIN_CLIP_BUFFER = queue.Queue()
_ENTERTAIN_BUFFER_FILLER_STARTED = False
_ENTERTAIN_BUFFER_LOCK = threading.Lock()

def _load_entertain_subscribers():
    try:
        with open(_ENTERTAIN_SUBSCRIBERS_FILE, 'r', encoding='utf-8') as fh:
            data = json.load(fh)
        return {int(x) for x in data if str(x).lstrip('-').isdigit()}
    except Exception:
        return set()

def _save_entertain_subscribers(items):
    try:
        with open(_ENTERTAIN_SUBSCRIBERS_FILE, 'w', encoding='utf-8') as fh:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            json.dump(sorted(items), fh)
    except Exception as e:
        log_err('save_entertain_subscribers', e)
_ENTERTAIN_SUBSCRIBERS = _load_entertain_subscribers()

def _fetch_entertain_clip_to_disk(overall_deadline):
    """بيدوّر على صوت حزين من مقاطع شورتس (بأعلى مشاهدات ضمن نتائج البحث)،
    ينزّله كـ mp3 ويقصّه لـ 60 ثانية، ويرجّع (clip_path, title) — أو None
    لو كل المحاولات فشلت."""
    try:
        query = random.choice(_ENTERTAIN_SEARCHES)
        results = _youtube_search_multi(query, limit=12)
        if not results:
            return None
    except Exception as e:
        log_err('fetch_entertain_clip_search', e)
        return None
    results = [c for c in results if not _already_sent_normalized('sent_entertain_vids', c[1])]
    if not results:
        return None
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    high_quality = [c for c in results if _YT_META_CACHE.get(c[1], {}).get('views', 0) >= _ENTERTAIN_MIN_VIEWS]
    pool = high_quality if len(high_quality) >= 2 else results[:]
    pool = sorted(pool, key=lambda c: _YT_META_CACHE.get(c[1], {}).get('views', 0), reverse=True)
    top = pool[:5] or pool
    random.shuffle(top)
    candidates = top + [c for c in pool if c not in top]
    for title, vid in candidates:
        remaining = overall_deadline - time.time()
        if remaining <= 10:
            break
        src_path = None
        clip_path = None
        try:
            url = f'https://www.youtube.com/watch?v={vid}'
            meta = _YT_META_CACHE.get(vid, {'title': title, 'duration': 0})
            src_path, title_raw, duration = download_media(url, media_type='mp3', deadline=min(120, remaining), known_meta=(meta.get('title') or title, meta.get('duration') or 0))
            os.makedirs('downloads', exist_ok=True)
            clip_path = os.path.join('downloads', f'sad_{hashlib.md5(vid.encode()).hexdigest()}.mp3')
            if shutil.which('ffmpeg'):
                proc = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src_path, '-t', '60', '-c:a', 'libmp3lame', '-b:a', '128k', clip_path], capture_output=True, timeout=90)
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                if proc.returncode != 0 or not os.path.exists(clip_path):
                    clip_path = src_path
            else:
                clip_path = src_path
            if src_path != clip_path and src_path and os.path.exists(src_path):
                try:
                    os.remove(src_path)
                except OSError:
                    pass
            _remember_unique('sent_entertain_vids', vid, limit=10000)
            return (clip_path, title_raw or title)
        except Exception as e:
            log_err('fetch_entertain_clip_to_disk', e)
            for path in {src_path, clip_path}:
                if path and os.path.exists(path):
                    try:
                        os.remove(path)
                    except OSError:
                        pass
            continue
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    return None

def _entertain_buffer_filler():
    """ثريد خلفية دايم الشغل — بيحافظ على مخزون _ENTERTAIN_BUFFER_SIZE صوت
    حزين جاهز على طول، بنفس أسلوب مخزون الإيدت."""
    while True:
        try:
            if _ENTERTAIN_CLIP_BUFFER.qsize() < _ENTERTAIN_BUFFER_SIZE:
                result = _fetch_entertain_clip_to_disk(time.time() + 150)
                if result:
                    _ENTERTAIN_CLIP_BUFFER.put(result)
                else:
                    time.sleep(10)
            else:
                time.sleep(5)
        except Exception as e:
            log_err('entertain_buffer_filler', e)
            time.sleep(10)

def start_entertain_buffer_filler():
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    global _ENTERTAIN_BUFFER_FILLER_STARTED
    with _ENTERTAIN_BUFFER_LOCK:
        if _ENTERTAIN_BUFFER_FILLER_STARTED:
            return
        _ENTERTAIN_BUFFER_FILLER_STARTED = True
    threading.Thread(target=_entertain_buffer_filler, daemon=True, name='entertain-buffer-filler').start()

def _send_entertain_clip(chat_id):
    """بياخد صوت حزين جاهز من المخزون ويبعته فورًا، ولو المخزون فاضي
    بيحمّل واحد مباشرة كخطة بديلة."""
    start_entertain_buffer_filler()
    clip_path, title = (None, None)
    try:
        clip_path, title = _ENTERTAIN_CLIP_BUFFER.get(timeout=45)
    except queue.Empty:
        pass
    if not clip_path:
        result = _fetch_entertain_clip_to_disk(time.time() + 150)
        if result:
            clip_path, title = result
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    if not clip_path:
        try:
            send_rich_text(chat_id, '⚠️ تعذر جلب صوت حزين حاليًا، هنجرب تلقائيًا بعد 5 دقائق.')
        except Exception as fallback_error:
            log_err('send_entertain_clip_fallback', fallback_error)
        return False
    try:
        with open(clip_path, 'rb') as audio:
            send_rich_media_audio(chat_id, audio, caption='🔄 اضغط الزر لتغيير', title=title, reply_markup=build_change_button('entertain'))
        return True
    except Exception as e:
        log_err('send_entertain_clip', e)
        return False
    finally:
        if clip_path and os.path.exists(clip_path):
            try:
                os.remove(clip_path)
            except OSError:
                pass

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _entertain_feed_worker(chat_id):
    try:
        while True:
            try:
                _send_entertain_clip(chat_id)
            except Exception as e:
                log_err('entertain_feed_worker_cycle', e)
            time.sleep(_ENTERTAIN_FEED_INTERVAL)
    finally:
        _ENTERTAIN_FEED_RUNNING.discard(chat_id)

def start_entertain_feed(chat_id):
    _ENTERTAIN_SUBSCRIBERS.add(int(chat_id))
    _save_entertain_subscribers(_ENTERTAIN_SUBSCRIBERS)
    if chat_id in _ENTERTAIN_FEED_RUNNING:
        return
    _ENTERTAIN_FEED_RUNNING.add(chat_id)
    threading.Thread(target=_entertain_feed_worker, args=(chat_id,), daemon=True, name=f'entertain-feed-{chat_id}').start()

def resume_entertain_feeds_on_startup():
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    for chat_id in list(_ENTERTAIN_SUBSCRIBERS):
        if chat_id in _ENTERTAIN_FEED_RUNNING:
            continue
        _ENTERTAIN_FEED_RUNNING.add(chat_id)
        threading.Thread(target=_entertain_feed_worker, args=(chat_id,), daemon=True, name=f'entertain-feed-start-{chat_id}').start()
_AZKAR_FEED_RUNNING = set()
_AZKAR_SUBSCRIBERS_FILE = os.path.join(BASE_DIR, 'azkar_feed_subscribers.json')
_AZKAR_FEED_INTERVAL = 600

def _load_azkar_subscribers():
    try:
        with open(_AZKAR_SUBSCRIBERS_FILE, 'r', encoding='utf-8') as fh:
            data = json.load(fh)
        return {int(x) for x in data if str(x).lstrip('-').isdigit()}
    except Exception:
        return set()

def _save_azkar_subscribers(items):
    try:
        with open(_AZKAR_SUBSCRIBERS_FILE, 'w', encoding='utf-8') as fh:
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            json.dump(sorted(items), fh)
    except Exception as e:
        log_err('save_azkar_subscribers', e)
_AZKAR_SUBSCRIBERS = _load_azkar_subscribers()

def _send_azkar(chat_id):
    try:
        result = feat_azkar()
        _send_feature_html(chat_id, result['content'] + '\n\n🔄 اضغط الزر لتغيير', reply_markup=build_change_button('azkar'))
        return True
    except Exception as e:
        log_err('send_azkar', e)
        return False

def _azkar_feed_worker(chat_id):
    try:
        while True:
            _send_azkar(chat_id)
            time.sleep(_AZKAR_FEED_INTERVAL)
    finally:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        _AZKAR_FEED_RUNNING.discard(chat_id)

def start_azkar_feed(chat_id):
    _AZKAR_SUBSCRIBERS.add(int(chat_id))
    _save_azkar_subscribers(_AZKAR_SUBSCRIBERS)
    if chat_id in _AZKAR_FEED_RUNNING:
        return
    _AZKAR_FEED_RUNNING.add(chat_id)
    threading.Thread(target=_azkar_feed_worker, args=(chat_id,), daemon=True, name=f'azkar-feed-{chat_id}').start()

def resume_azkar_feeds_on_startup():
    for chat_id in list(_AZKAR_SUBSCRIBERS):
        if chat_id in _AZKAR_FEED_RUNNING:
            continue
        _AZKAR_FEED_RUNNING.add(chat_id)
        threading.Thread(target=_azkar_feed_worker, args=(chat_id,), daemon=True, name=f'azkar-feed-start-{chat_id}').start()
_QUOTE_FEED_RUNNING = set()
_QUOTE_SUBSCRIBERS_FILE = os.path.join(BASE_DIR, 'quote_feed_subscribers.json')
_QUOTE_FEED_INTERVAL = 600

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _load_quote_subscribers():
    try:
        with open(_QUOTE_SUBSCRIBERS_FILE, 'r', encoding='utf-8') as fh:
            data = json.load(fh)
        return {int(x) for x in data if str(x).lstrip('-').isdigit()}
    except Exception:
        return set()

def _save_quote_subscribers(items):
    try:
        with open(_QUOTE_SUBSCRIBERS_FILE, 'w', encoding='utf-8') as fh:
            json.dump(sorted(items), fh)
    except Exception as e:
        log_err('save_quote_subscribers', e)
_QUOTE_SUBSCRIBERS = _load_quote_subscribers()

def _send_quote(chat_id):
    try:
        result = feat_quote()
        _send_feature_html(chat_id, result['content'] + '\n\n🔄 اضغط الزر لتغيير', reply_markup=build_change_button('quote'))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return True
    except Exception as e:
        log_err('send_quote', e)
        return False

def _quote_feed_worker(chat_id):
    try:
        while True:
            _send_quote(chat_id)
            time.sleep(_QUOTE_FEED_INTERVAL)
    finally:
        _QUOTE_FEED_RUNNING.discard(chat_id)

def start_quote_feed(chat_id):
    _QUOTE_SUBSCRIBERS.add(int(chat_id))
    _save_quote_subscribers(_QUOTE_SUBSCRIBERS)
    if chat_id in _QUOTE_FEED_RUNNING:
        return
    _QUOTE_FEED_RUNNING.add(chat_id)
    threading.Thread(target=_quote_feed_worker, args=(chat_id,), daemon=True, name=f'quote-feed-{chat_id}').start()

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def resume_quote_feeds_on_startup():
    for chat_id in list(_QUOTE_SUBSCRIBERS):
        if chat_id in _QUOTE_FEED_RUNNING:
            continue
        _QUOTE_FEED_RUNNING.add(chat_id)
        threading.Thread(target=_quote_feed_worker, args=(chat_id,), daemon=True, name=f'quote-feed-start-{chat_id}').start()
_MEME_SUBREDDITS = ['Egy_Memes', 'arabfunny', 'ArabFunny', 'EgyptMemes']
_MEME_HEADERS = {'User-Agent': 'MusicBot/1.0 (funny-content-fetcher)'}

def feat_meme():
    try:
        subs = list(_MEME_SUBREDDITS)
        random.shuffle(subs)
        for sub in subs:
            r = requests.get(f'https://www.reddit.com/r/{sub}/hot.json?limit=50', headers=_MEME_HEADERS, timeout=15)
            r.raise_for_status()
            posts = r.json().get('data', {}).get('children', [])
            random.shuffle(posts)
            for item in posts:
                data = item.get('data', {})
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                title = (data.get('title') or '').strip()
                url = (data.get('url_overridden_by_dest') or data.get('url') or '').strip()
                post_id = data.get('id') or url
                if data.get('over_18') or data.get('is_video') or (not url) or (not re.search('\\.(?:jpg|jpeg|png|gif|webp)(?:\\?.*)?$', url, re.I)) or contains_explicit_content(title) or _already_sent_normalized('sent_memes', str(post_id)):
                    continue
                _remember_unique('sent_memes', str(post_id), limit=10000)
                return {'type': 'photo', 'content': url, 'caption': f'😂 {title}\n\n📍 r/{sub}'}
        raise RuntimeError('no-new-arabic-meme')
    except Exception as e:
        log_err('feat_meme_reddit', e)
        try:
            for sub in random.sample(_MEME_SUBREDDITS, len(_MEME_SUBREDDITS)):
                mr = requests.get(f'https://meme-api.com/gimme/{sub}', timeout=15)
                if not mr.ok:
                    continue
                md = mr.json()
                mkey = md.get('url') or md.get('postLink') or ''
                mtitle = (md.get('title') or '').strip()
                if md.get('nsfw') or not mkey or contains_explicit_content(mtitle) or _already_sent_normalized('sent_memes', mkey):
                    continue
                # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
                _remember_unique('sent_memes', mkey, limit=10000)
                return {'type': 'photo', 'content': mkey, 'caption': f'😂 {mtitle}\n\n📍 r/{sub}'}
            r = requests.get('https://meme-api.com/gimme', timeout=15)
            r.raise_for_status()
            data = r.json()
            key = data.get('url') or data.get('postLink') or ''
            if data.get('nsfw') or not key or _already_sent_normalized('sent_memes', key):
                return {'type': 'text', 'content': '⚠️ لم أجد ميم عربي جديد حاليًا، جرّب زر تغيير بعد قليل.'}
            _remember_unique('sent_memes', key, limit=10000)
            return {'type': 'photo', 'content': key, 'caption': f'😂 {data.get('title', '')}'}
        except Exception as e2:
            log_err('feat_meme', e2)
            return {'type': 'text', 'content': '⚠️ حصل خطأ في جلب ميمز جديدة، جرّب تاني بعد شوية.'}
FEATURES_ROWS = [[('📖', 'قران', 'quran'), ('🕌', 'اذكار', 'azkar')], [('✒️', 'شعر', 'poem'), ('💬', 'اقتباسات', 'quote')], [('💬', 'صراحه', 'saraha'), ('😂', 'ميمز', 'tiktok_meme')], [('🎧', 'اطربني', 'entertain')], [('✂️', 'ايدت', 'edit')]]
FEATURE_FETCHERS = {'quote': start_quote_feed, 'poem': feat_poem, 'saraha': feat_saraha, 'azkar': start_azkar_feed, 'quran': feat_quran, 'meme': feat_meme, 'tiktok_meme': _send_tiktok_meme_feature, 'entertain': start_entertain_feed, 'edit': start_edit_feed}
FEATURE_LABELS = {label: key for row in FEATURES_ROWS for emoji, label, key in row}
_FEED_START_FUNCS = {'edit': start_edit_feed, 'entertain': start_entertain_feed, 'azkar': start_azkar_feed, 'quote': start_quote_feed}
_FEED_SEND_ONE_FUNCS = {'edit': _send_edit_clip, 'entertain': _send_entertain_clip, 'azkar': _send_azkar, 'quote': _send_quote, 'tiktok_meme': _send_tiktok_meme_feature}
_FEED_RUNNING_SETS = {'edit': _EDIT_FEED_RUNNING, 'entertain': _ENTERTAIN_FEED_RUNNING, 'azkar': _AZKAR_FEED_RUNNING, 'quote': _QUOTE_FEED_RUNNING}

# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
def _open_recurring_feed(chat_id, key):
    """بتفتح فيد متجدد (ايدت/اطربني/أذكار/اقتباسات): بتضمن إن ثريد التجديد
    شغال في الخلفية (اشتراك)، وكمان *دايمًا* بتبعت عنصر واحد فورًا من
    المخزون — سواء ده أول اشتراك (الثريد الجديد بيبعت أول عنصر لوحده) أو
    المستخدم ضغط الزرار تاني وهو مشترك أصلاً. قبل كده الحالة التانية
    كانت بترجع من غير أي رد لحد ما يجي معاد التجديد التلقائي التالي
    (ممكن يوصل لـ 10 دقايق) — عشان كده كان حاسس إن ايدت/اطربني أحيانًا
    'مش بيبعتوا حاجة'."""
    start_feed = _FEED_START_FUNCS.get(key)
    if not start_feed:
        return False
    send_one = _FEED_SEND_ONE_FUNCS.get(key)
    running_set = _FEED_RUNNING_SETS.get(key)
    already_running = running_set is not None and int(chat_id) in running_set
    start_feed(chat_id)
    if already_running and send_one:
        send_one(chat_id)
    return True

def build_features_menu():
    # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
    mk = types.ReplyKeyboardMarkup(row_width=2, resize_keyboard=True, one_time_keyboard=False)
    for row in FEATURES_ROWS:
        buttons = []
        for _emoji, label, _key in row:
            try:
                buttons.append(types.KeyboardButton(text=label, style='danger', icon_custom_emoji_id=CE['pack_map']))
            except (TypeError, ValueError):
                buttons.append(types.KeyboardButton(text=label))
        mk.row(*buttons)
    return mk

def build_change_button(key):
    mk = types.InlineKeyboardMarkup()
    mk.row(dbtn('تغيير', 'refresh', callback_data=f'featregen|{key}', style='danger'))
    return mk

# تشغيل ميزات المحتوى بالخلفية حتى لا تتوقف استجابة الأوامر والأزرار أثناء جلب الشبكة.
_FEATURE_JOBS = set()
_FEATURE_JOBS_LOCK = threading.Lock()

def _run_feature_job(chat_id, key):
    job_key = (chat_id, key)
    with _FEATURE_JOBS_LOCK:
        if job_key in _FEATURE_JOBS:
            return False
        _FEATURE_JOBS.add(job_key)

    def _worker():
        try:
            if key == 'story':
                start_story_feed(chat_id)
                return
            send_one = _FEED_SEND_ONE_FUNCS.get(key)
            if send_one:
                send_one(chat_id)
            else:
                send_feature_content(chat_id, key)
        except Exception as e:
            _notify_admin_error(f'feature_job_{key}', e)
            try:
                send_rich_text(chat_id, '⚠️ حصل خطأ، حاول مرة ثانية.')
            except Exception:
                pass
        finally:
            with _FEATURE_JOBS_LOCK:
                _FEATURE_JOBS.discard(job_key)

    threading.Thread(
        target=_worker,
        daemon=True,
        name=f'feature-{str(key)[:24]}'
    ).start()
    return True

def send_feature_content(chat_id, key):
    fetcher = FEATURE_FETCHERS.get(key)
    if not fetcher:
        _notify_admin_error(f'feature_{key}', Exception('مفتاح ميزة غير معروف (fetcher غير موجود)'))
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        return
    try:
        result = fetcher()
    except Exception as e:
        _notify_admin_error(f'feature_{key}', e)
        send_rich_text(chat_id, '⚠️ حصل خطأ، جرب تاني.')
        return
    kb = build_change_button(key)
    hint = '\n\n🔄 اضغط الزر لتغيير'
    try:
        t = result['type']
        if t == 'text':
            if result.get('html'):
                _send_feature_html(chat_id, result['content'] + hint, reply_markup=kb)
            else:
                _send_feature_text(chat_id, result['content'] + hint, reply_markup=kb)
        elif t == 'photo':
            send_rich_media_photo(chat_id, result['content'], caption=result.get('caption', '') + hint, reply_markup=kb)
        elif t == 'audio':
            audio_source = result['content']
            if isinstance(audio_source, str) and audio_source.startswith(('http://', 'https://')):
                audio_response = requests.get(
                    audio_source,
                    headers={'User-Agent': 'Mozilla/5.0'},
                    timeout=(15, 90),
                )
                audio_response.raise_for_status()
                if not audio_response.content:
                    raise RuntimeError('ملف التلاوة فارغ')
                audio_source = io.BytesIO(audio_response.content)
                audio_source.name = 'quran_recitation.mp3'
            send_rich_media_audio(chat_id, audio_source, caption=result.get('caption', '') + hint, reply_markup=kb)
        elif t == 'video':
            # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
            send_rich_media_video(chat_id, result['content'], caption=result.get('caption', '') + hint, reply_markup=kb)
        elif t == 'animation':
            send_rich_media_animation(chat_id, result['content'], caption=result.get('caption', '') + hint, reply_markup=kb)
        elif t == 'document':
            doc_path = result['content']
            with open(doc_path, 'rb') as doc_file:
                send_rich_media_document(chat_id, doc_file, caption=result.get('caption', '') + hint, reply_markup=kb)
            if os.path.exists(doc_path):
                try:
                    os.remove(doc_path)
                except OSError:
                    pass
    except Exception as e:
        _notify_admin_error(f'feature_send_{key}', e)
        send_rich_text(chat_id, '⚠️ حصل خطأ في إرسال المحتوى، جرب تاني.')

@bot.callback_query_handler(func=lambda c: c.data and c.data.startswith('feat|'))
def on_feature_button(call):
    try:
        key = call.data.split('|', 1)[1]
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        answer_callback_no_emoji(call.id)
        chat_id = call.message.chat.id
        _run_feature_job(chat_id, key)
        return
    except Exception as e:
        _notify_admin_error('on_feature_button', e)

@bot.callback_query_handler(func=lambda c: c.data and c.data.startswith('featregen|'))
def on_feature_regen(call):
    try:
        key = call.data.split('|', 1)[1]
        answer_callback_no_emoji(call.id, '🔄 جاري التجديد...')
        chat_id = call.message.chat.id
        if not _run_feature_job(chat_id, key):
            answer_callback_no_emoji(call.id, '⏳ الميزة قيد التجهيز، انتظر لحظة.')
        return
    except Exception as e:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        _notify_admin_error('on_feature_regen', e)
logger.info(f'✅ Bot @{BOT_USERNAME} is starting...')
if _cookie_file_valid(YTDLP_COOKIES_FILE):
    logger.info('✅ كوكيز يوتيوب جاهزة (cookies.txt) — هتُستخدم تلقائيًا في كل التحميلات')
else:
    logger.warning('⚠️ مفيش ملف كوكيز (cookies.txt) جنب البوت — الفيديوهات المحمية ممكن تترفض')
load_session_file_on_startup()
apply_bot_identity_on_startup()
load_group_replies_on_startup()
load_group_ranks_on_startup()
relaunch_saved_child_bots()
start_edit_buffer_filler()
start_entertain_buffer_filler()
start_tiktok_meme_worker()
threading.Thread(target=night_mode_loop, daemon=True).start()
_ORIGINAL_PROCESS_NEW_UPDATES = bot.process_new_updates

def _gate_process_new_updates(updates):
    allowed = []
    for upd in updates:
        # 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
        try:
            msg = getattr(upd, 'message', None)
            call = getattr(upd, 'callback_query', None)
            if msg is not None and msg.chat.type == 'private' and msg.from_user and (not is_developer(msg.from_user.id)):
                if force_sub_wall(msg):
                    continue
            elif call is not None and call.message is not None and (call.message.chat.type == 'private') and call.from_user and (not is_developer(call.from_user.id)) and (not (call.data and call.data.startswith('fs_'))):
                ok, _missing = check_force_sub(call.from_user.id)
                if not ok:
                    try:
                        answer_callback_no_emoji(call.id, '⚠️ لازم تشترك في قناة البوت الأول عشان تقدر تستخدمه.', show_alert=True)
                    except Exception:
                        pass
                    force_sub_wall(call.message, call.from_user.id)
                    continue
        except Exception as e:
            log_err('force_sub_gate', e)
        allowed.append(upd)
    if allowed:
        _ORIGINAL_PROCESS_NEW_UPDATES(allowed)
# 3MH TECHNOLOGIES | t.me/j49_c | 3mh.pages.dev
bot.process_new_updates = _gate_process_new_updates
_load_group_feature_settings()
try:
    bot.remove_webhook()
    logger.info('✅ Webhook removed — starting infinity_polling')
    bot.infinity_polling(timeout=60, long_polling_timeout=30, allowed_updates=list(telebot_util.update_types), skip_pending=True, logger_level=logging.INFO)
except Exception as e:
    log_err('infinity_polling', e)
finally:
    logger.info(f'Bot @{BOT_USERNAME} stopped.')