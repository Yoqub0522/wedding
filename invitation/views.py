from urllib.parse import quote

from django.http import JsonResponse
from django.shortcuts import render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .models import Wish, WeddingInfo
from .telegram import send_wish

MONTHS = ["yanvar", "fevral", "mart", "aprel", "may", "iyun", "iyul",
          "avgust", "sentabr", "oktabr", "noyabr", "dekabr"]


def index(request):
    info = WeddingInfo.get()
    dt = timezone.localtime(info.event_datetime)
    ctx = {
        "info": info,
        "date_text": f"{dt.day}-{MONTHS[dt.month - 1]}, {dt.year}",
        "time_text": dt.strftime("%H:%M"),
        "event_iso": dt.isoformat(),
        "map_src": f"https://maps.google.com/maps?q={quote(info.map_query)}&output=embed",
        "map_link": f"https://www.google.com/maps/search/?api=1&query={quote(info.map_query)}",
        "wishes": Wish.objects.all()[:30],
    }
    return render(request, "invitation/index.html", ctx)


@require_POST
def add_wish(request):
    name = request.POST.get("name", "").strip()[:80]
    text = request.POST.get("text", "").strip()[:1000]
    if request.POST.get("website"):  # honeypot: botlar to'ldiradi
        return JsonResponse({"ok": True})
    if len(name) < 2 or len(text) < 2:
        return JsonResponse({"ok": False, "error": "Ism va tilakni to'ldiring."}, status=400)
    wish = Wish.objects.create(name=name, text=text)
    wish.sent_to_telegram = send_wish(name, text)
    wish.save(update_fields=["sent_to_telegram"])
    return JsonResponse({"ok": True, "name": wish.name, "text": wish.text})
