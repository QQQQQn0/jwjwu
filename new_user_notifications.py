"""Persistent first-time /start notifications for Wolf bot developers."""
from __future__ import annotations

import json
import logging
import os
import threading
from datetime import datetime, timezone
from pathlib import Path

logger = logging.getLogger("BOT")
_LOCK = threading.Lock()


def notify_new_user(bot, message, developer_ids, data_file=None):
    """Notify configured developers once per Telegram user, then return."""
    user = getattr(message, "from_user", None)
    if not user or getattr(user, "is_bot", False):
        return False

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

    user_id = str(user.id)
    with _LOCK:
        try:
            with data_file.open("r", encoding="utf-8") as fh:
                stored = json.load(fh)
            seen = set(str(x) for x in stored) if isinstance(stored, list) else set()
        except FileNotFoundError:
            seen = set()
        except Exception:
            logger.exception("NEW_USER | failed reading first-start database")
            return False

        if user_id in seen:
            return False

        seen.add(user_id)
        data_file.parent.mkdir(parents=True, exist_ok=True)
        temp = data_file.with_suffix(data_file.suffix + ".tmp")
        try:
            with temp.open("w", encoding="utf-8") as fh:
                json.dump(sorted(seen), fh, ensure_ascii=False)
            os.replace(temp, data_file)
        except Exception:
            logger.exception("NEW_USER | failed saving first-start database")
            try:
                temp.unlink(missing_ok=True)
            except Exception:
                pass
            return False

    username = getattr(user, "username", None)
    first_name = getattr(user, "first_name", None) or "غير معروف"
    display_username = f"@{username}" if username else "غير متوفر"
    joined_at = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    notice = (
        "🆕 مستخدم جديد دخل البوت\\n\\n"
        f"👤 الاسم: {first_name}\\n"
        f"🔗 اليوزر: {display_username}\\n"
        f"🆔 الآيدي: {user_id}\\n"
        f"🕒 الوقت: {joined_at}"
    )
    for developer_id in ids:
        try:
            bot.send_message(developer_id, notice)
        except Exception:
            logger.exception("NEW_USER | notification failed for developer %s", developer_id)
    return True
