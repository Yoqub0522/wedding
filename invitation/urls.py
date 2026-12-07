from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("wish/", views.add_wish, name="add_wish"),
]
