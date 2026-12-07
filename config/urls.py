from django.contrib import admin
from django.urls import include, path

admin.site.site_header = "Taklifnoma boshqaruvi"
admin.site.site_title = "Taklifnoma"

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("invitation.urls")),
]
