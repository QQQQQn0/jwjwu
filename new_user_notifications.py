"""Notify bot developers once when a Telegram user first starts the bot.

Import and call register_new_user_notifications(bot, DEVELOPER_IDS) after
the TeleBot instance and DEVELOPER_IDS have been initialized.
"""
from __future__ import annotations

import json
import logging
import os
import threading
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger("BOT")
_LOCK = threading.Lock()


def register_new_user_notifications(bot, developer_ids, data_file=None):
    """Register a /start handler and notify developers only for first-time users."""
    ids = []
    for value in (developer_ids or []):
        try:
            ids.append(int(value))
        except (TypeError, ValueError):
            continue

    if data_file is None:
        data_file = Path(__file__).with_name("new_users_seen.json")
    else:
        data_file = Path(data_file)

    def load_seen():
        try:
            with data_file.open("r", encoding="utf-8") as fh:
                value = json.load(fh)
            return set(str(x) for x in value) if isinstance(value, list) else set()
        except FileNotFoundError:
            return set()
        except Exception:
            logger.exception("NEW_USER | could not read seen-users file")
            return set()

    def save_seen(seen):
        data_file.parent.mkdir(parents=True, exist_ok=True)
        temp = data_file.with_suffix(data_file.suffix + ".tmp")
        with temp.open("w", encoding="utf-8") as fh:
            json.dump(sorted(seen), fh, ensure_ascii=False)
        os.replace(temp, data_file)

    @bot.message_handler(commands=["start"], content_types=["text"])
    def _notify_first_start(message):
        user = getattr(message, "from_user", None)
        if not user or getattr(user, "is_bot", False):
            return

        user_id = str(user.id)
        with _LOCK:
            seen = load_seen()
            if user_id in seen:
                return
            seen.add(user_id)
            try:
                save_seen(seen)
            except Exception:
                logger.exception("NEW_USER | could not save seen-users file")
                return

        username = getattr(user, "username", None)
        first_name = getattr(user, "first_name", None) or "غير معروف"
        display_username = f"@{username}" if username else "غير متوفر"
        joined_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
        notice = (
            "🆕 مستخدم جديد دخل البوت\n\n"
            f"👤 الاسم: {first_name}\n"
            f"🔗 اليوزر: {display_username}\n"
            f"🆔 الآيدي: {user_id}\n"
            f"🕒 الوقت: {joined_at}"
        )
        for developer_id in ids:
            try:
                bot.send_message(developer_id, notice)
            except Exception:
                logger.exception(
                    "NEW_USER | notification failed for developer %s",
                    developer_id,
                )

    return _notify_first_start
