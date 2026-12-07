from datetime import datetime
from zoneinfo import ZoneInfo

from django.db import models


def default_event_dt():
    return datetime(2026, 12, 28, 17, 30, tzinfo=ZoneInfo("Asia/Tashkent"))


class WeddingInfo(models.Model):
    groom = models.CharField("Kuyov", max_length=60, default="Diyor")
    bride = models.CharField("Kelin", max_length=60, default="Sabrina")
    venue_name = models.CharField("To'yxona nomi", max_length=120, default="Shirin Bobo to'yxonasi")
    address = models.CharField("Manzil", max_length=255, blank=True)
    map_query = models.CharField(
        "Xarita qidiruvi", max_length=255, default="Shirin Bobo to'yxonasi",
        help_text="Google Maps'da qidiriladigan matn (aniq manzil yoki koordinata, masalan 41.311,69.279)",
    )
    event_datetime = models.DateTimeField("To'y sanasi va vaqti", default=default_event_dt)

    class Meta:
        verbose_name = "To'y ma'lumoti"
        verbose_name_plural = "To'y ma'lumoti"

    def __str__(self):
        return f"{self.groom} va {self.bride}"

    @classmethod
    def get(cls):
        obj = cls.objects.first()
        return obj or cls.objects.create()


class Wish(models.Model):
    name = models.CharField("Ism", max_length=80)
    text = models.TextField("Tilak", max_length=1000)
    created_at = models.DateTimeField("Vaqti", auto_now_add=True)
    sent_to_telegram = models.BooleanField("Telegramga yuborildi", default=False)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Tilak"
        verbose_name_plural = "Tilaklar kitobi"

    def __str__(self):
        return f"{self.name}: {self.text[:30]}"
