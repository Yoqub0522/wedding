import html
import logging

import requests
from django.conf import settings

log = logging.getLogger(__name__)


def send_wish(name: str, text: str) -> bool:
    """Tilakni Telegram botga yuboradi. Muvaffaqiyatli bo'lsa True."""
    token, chat_id = settings.TELEGRAM_BOT_TOKEN, settings.TELEGRAM_CHAT_ID
    if not token or not chat_id:
        log.warning("Telegram sozlanmagan (TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID)")
        return False
    msg = f"💌 <b>Yangi tilak</b>\n\n👤 <b>{html.escape(name)}</b>\n{html.escape(text)}"
    try:
        r = requests.post(
            f"https://api.telegram.org/bot{token}/sendMessage",
            json={"chat_id": chat_id, "text": msg, "parse_mode": "HTML"},
            timeout=8,
        )
        return r.ok
    except requests.RequestException as e:
        log.error("Telegram xatosi: %s", e)
        return False
