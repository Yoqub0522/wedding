from django.contrib import admin

from .models import Wish, WeddingInfo


@admin.register(WeddingInfo)
class WeddingInfoAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return not WeddingInfo.objects.exists()


@admin.register(Wish)
class WishAdmin(admin.ModelAdmin):
    list_display = ("name", "short", "created_at", "sent_to_telegram")
    list_filter = ("sent_to_telegram",)
    search_fields = ("name", "text")

    @admin.display(description="Tilak")
    def short(self, obj):
        return obj.text[:60]
