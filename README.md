# Diyor & Sabrina — to'y taklifnomasi (Django)

## Ishga tushirish
```bash
pip install -r requirements.txt
cp .env.example .env        # TELEGRAM_BOT_TOKEN va TELEGRAM_CHAT_ID ni to'ldiring
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Sayt: http://127.0.0.1:8000/ — Admin: http://127.0.0.1:8000/admin/

## Sozlash
- **Musiqa:** `invitation/static/invitation/music/music.mp3` ga o'zingizning faylni qo'ying.
- **Xarita:** admin → "To'y ma'lumoti" → "Xarita qidiruvi" (aniq manzil yoki koordinata) va "Manzil".
- **Sana/vaqt, ismlar:** ham shu yerda (standart: 28-dekabr 2026, 17:30).
- **Telegram:** BotFather'dan token oling, botga /start yozing, chat ID ni `.env` ga kiriting.
- **Production:** `DJANGO_DEBUG=0`, `DJANGO_ALLOWED_HOSTS=sizning-domen.uz`, `python manage.py collectstatic`.
